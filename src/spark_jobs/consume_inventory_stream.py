from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col
from pyspark.sql.types import StructType, StringType, TimestampType, IntegerType
import os

KAFKA_BOOTSTRAP_SERVERS = "host.docker.internal:9092"  # Use host.docker.internal to access host services
KAFKA_TOPIC = "inventory-movements"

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

schema = StructType() \
    .add("event_id", StringType()) \
    .add("timestamp", StringType()) \
    .add("product_id", StringType()) \
    .add("warehouse_id", StringType()) \
    .add("movement_type", StringType()) \
    .add("quantity", IntegerType())

def write_to_postgres(df, epoch_id):
    df.write \
      .jdbc(url=POSTGRES_URL,
            table="inventory_stream_aggregates",
            mode="append",
            properties=POSTGRES_PROPERTIES)

if __name__ == "__main__":
    spark = SparkSession.builder \
        .appName("RealTimeInventoryStream") \
        .config("spark.jars.packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0,org.postgresql:postgresql:42.2.18") \
        .config("spark.driver.extraJavaOptions", "-Dio.netty.tryReflectionSetAccessible=true --add-opens java.base/java.lang=ALL-UNNAMED --add-opens java.base/java.lang.invoke=ALL-UNNAMED --add-opens java.base/java.lang.reflect=ALL-UNNAMED --add-opens java.base/java.io=ALL-UNNAMED --add-opens java.base/java.net=ALL-UNNAMED --add-opens java.base/java.nio=ALL-UNNAMED --add-opens java.base/java.util=ALL-UNNAMED --add-opens java.base/java.util.concurrent=ALL-UNNAMED --add-opens java.base/java.util.concurrent.atomic=ALL-UNNAMED --add-opens java.base/sun.nio.ch=ALL-UNNAMED --add-opens java.base/sun.nio.cs=ALL-UNNAMED --add-opens java.base/sun.security.action=ALL-UNNAMED --add-opens java.base/sun.util.calendar=ALL-UNNAMED --add-opens java.security.jgss/sun.security.krb5=ALL-UNNAMED") \
        .master("local[*]") \
        .getOrCreate()

    raw_stream = spark.readStream \
        .format("kafka") \
        .option("kafka.bootstrap.servers", KAFKA_BOOTSTRAP_SERVERS) \
        .option("subscribe", KAFKA_TOPIC) \
        .option("startingOffsets", "earliest") \
        .load()

    df = raw_stream.selectExpr("CAST(value AS STRING) as json_str")
    inventory = df.select(from_json("json_str", schema).alias("data")).select("data.*")
    inventory = inventory.withColumn("timestamp", col("timestamp").cast(TimestampType()))

    agg = inventory.groupBy(
        col("warehouse_id"),
        col("product_id"),
        col("movement_type")
    ).sum("quantity").withColumnRenamed("sum(quantity)", "total_quantity")

    # Write streaming results to PostgreSQL
    query = agg.writeStream \
        .outputMode("update") \
        .foreachBatch(write_to_postgres) \
        .option("checkpointLocation", "/tmp/spark_checkpoints/inventory") \
        .trigger(processingTime="30 seconds") \
        .start()

    query.awaitTermination()