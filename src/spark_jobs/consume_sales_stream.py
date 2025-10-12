from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col
from pyspark.sql.types import StructType, StringType, TimestampType, IntegerType, DoubleType

KAFKA_BOOTSTRAP_SERVERS = "localhost:9092"
KAFKA_TOPIC = "sales-transactions"

# Define schema for sales transaction
schema = StructType() \
    .add("transaction_id", StringType()) \
    .add("timestamp", StringType()) \
    .add("product_id", StringType()) \
    .add("warehouse_id", StringType()) \
    .add("quantity", IntegerType()) \
    .add("price", DoubleType())

if __name__ == "__main__":
    spark = SparkSession.builder \
        .appName("RealTimeSalesStream") \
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
        .format("console") \
        .option("truncate", "false") \
        .trigger(processingTime="30 seconds") \
        .start()

    query.awaitTermination()
