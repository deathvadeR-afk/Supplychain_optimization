from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col
from pyspark.sql.types import StructType, StringType, TimestampType, IntegerType, DoubleType
import os

KAFKA_BOOTSTRAP_SERVERS = "host.docker.internal:9092"  # Use host.docker.internal to access host services
KAFKA_TOPIC = "sales-transactions"

# Read DB credentials from env
POSTGRES_HOST = os.getenv('POSTGRES_HOST', 'host.docker.internal')  # Use host.docker.internal to access host services
POSTGRES_PORT = os.getenv('POSTGRES_PORT', '5432')
POSTGRES_DB = os.getenv('POSTGRES_DB', 'supply_chain')
POSTGRES_USER = os.getenv('POSTGRES_USER', 'postgres')
POSTGRES_PASSWORD = os.getenv('POSTGRES_PASSWORD', 'postgres')

POSTGRES_URL = (
    f"jdbc:postgresql://{POSTGRES_HOST}:"
    f"{POSTGRES_PORT}/"
    f"{POSTGRES_DB}"
)
POSTGRES_PROPERTIES = {
    "user": POSTGRES_USER,
    "password": POSTGRES_PASSWORD,
    "driver": "org.postgresql.Driver"
}

# Define schema for sales transaction
schema = StructType() \
    .add("transaction_id", StringType()) \
    .add("timestamp", StringType()) \
    .add("product_id", StringType()) \
    .add("warehouse_id", StringType()) \
    .add("quantity", IntegerType()) \
    .add("price", DoubleType())

def write_to_postgres(df, epoch_id):
    df.write \
      .jdbc(url=POSTGRES_URL,
            table="sales_stream_aggregates",
            mode="append",
            properties=POSTGRES_PROPERTIES)

if __name__ == "__main__":
    spark = SparkSession.builder \
        .appName("RealTimeSalesStream") \
        .config("spark.jars.packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0,org.postgresql:postgresql:42.2.18") \
        .config("spark.driver.extraJavaOptions", "-Dio.netty.tryReflectionSetAccessible=true --add-opens java.base/java.lang=ALL-UNNAMED --add-opens java.base/java.lang.invoke=ALL-UNNAMED --add-opens java.base/java.lang.reflect=ALL-UNNAMED --add-opens java.base/java.io=ALL-UNNAMED --add-opens java.base/java.net=ALL-UNNAMED --add-opens java.base/java.nio=ALL-UNNAMED --add-opens java.base/java.util=ALL-UNNAMED --add-opens java.base/java.util.concurrent=ALL-UNNAMED --add-opens java.base/java.util.concurrent.atomic=ALL-UNNAMED --add-opens java.base/sun.nio.ch=ALL-UNNAMED --add-opens java.base/sun.nio.cs=ALL-UNNAMED --add-opens java.base/sun.security.action=ALL-UNNAMED --add-opens java.base/sun.util.calendar=ALL-UNNAMED --add-opens java.security.jgss/sun.security.krb5=ALL-UNNAMED") \
        .master("local[*]") \
        .getOrCreate()

    # Read from Kafka
    raw_stream = spark.readStream \
        .format("kafka") \
        .option("kafka.bootstrap.servers", KAFKA_BOOTSTRAP_SERVERS) \
        .option("subscribe", KAFKA_TOPIC) \
        .option("startingOffsets", "earliest") \
        .load()

    # Parse the value as JSON
    df = raw_stream.selectExpr("CAST(value AS STRING) as json_str")
    sales = df.select(from_json("json_str", schema).alias("data")).select("data.*")
    sales = sales.withColumn("timestamp", col("timestamp").cast(TimestampType()))

    # Example aggregation: Total quantity sold per warehouse (last 1 minute)
    agg = sales.groupBy(
        col("warehouse_id"),
        col("product_id")
    ).sum("quantity").withColumnRenamed("sum(quantity)", "quantity_sold")

    query = agg.writeStream \
        .outputMode("complete") \
        .foreachBatch(write_to_postgres) \
        .option("checkpointLocation", "/tmp/spark_checkpoints/sales") \
        .trigger(processingTime="30 seconds") \
        .start()

    query.awaitTermination()