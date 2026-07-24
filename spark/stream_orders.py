# from pyspark.sql import SparkSession

# spark = (
#     SparkSession.builder
#     .appName("EcommerceStreaming")
#     .master("local[*]")
#     .config(
#         "spark.jars.packages",
#         "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.1"
#     )
#     .getOrCreate()
# )

# spark.sparkContext.setLogLevel("WARN")

# df = (
#     spark.readStream
#          .format("kafka")
#          .option("kafka.bootstrap.servers", "localhost:9092")
#          .option("subscribe", "orders")
#          .option("startingOffsets", "earliest")
#          .load()
# )

# df.selectExpr("CAST(value AS STRING)") \
#   .writeStream \
#   .format("console") \
#   .outputMode("append") \
#   .start() \
#   .awaitTermination()


from pyspark.sql import SparkSession
from pyspark.sql.functions import col, from_json
from spark.schema import order_schema
from delta import configure_spark_with_delta_pip

builder = (
    SparkSession.builder
    .appName("EcommerceStreaming")
    .master("local[*]")
    .config(
        "spark.sql.extensions",
        "io.delta.sql.DeltaSparkSessionExtension"
    )
    .config(
        "spark.sql.catalog.spark_catalog",
        "org.apache.spark.sql.delta.catalog.DeltaCatalog"
    )
)

spark = configure_spark_with_delta_pip(
    builder,
    extra_packages=[
        "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.1"
    ]
).getOrCreate()

spark.sparkContext.setLogLevel("WARN")

BRONZE_PATH = "delta/bronze/orders"
CHECKPOINT_PATH = "checkpoints/bronze_orders"

raw_df = (
    spark.readStream
         .format("kafka")
         .option("kafka.bootstrap.servers", "localhost:9092")
         .option("subscribe", "orders")
         .option("startingOffsets", "earliest")
         .load()
)

parsed_df = (
    raw_df
        .select(
            from_json(
                col("value").cast("string"),
                order_schema
            ).alias("data")
        )
        .select("data.*")
)

query = (
    parsed_df.writeStream
        .format("delta")
        .outputMode("append")
        .option("checkpointLocation", CHECKPOINT_PATH)
        .start(BRONZE_PATH)
)

query.awaitTermination()
