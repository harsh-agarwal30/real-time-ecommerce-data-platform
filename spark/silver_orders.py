from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col,
    current_timestamp,
    hour,
    to_date,
    to_timestamp,
)
from delta import configure_spark_with_delta_pip

builder = (
    SparkSession.builder
    .appName("SilverLayer")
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

spark = configure_spark_with_delta_pip(builder).getOrCreate()

bronze_df = (
    spark.readStream
        .format("delta")
        .load("delta/bronze/orders")
)

silver_df = (
    bronze_df
        .dropDuplicates(["order_id"])
        .filter(col("order_id").isNotNull())
        .filter(col("quantity") > 0)
        .filter(col("total_amount") > 0)
        .withColumn(
            "event_timestamp",
            to_timestamp(col("timestamp"))
        )
        .withColumn(
            "order_date",
            to_date(col("event_timestamp"))
        )
        .withColumn(
            "order_hour",
            hour(col("event_timestamp"))
        )
        .withColumn(
            "processing_time",
            current_timestamp()
        )
)

query = (
    silver_df.writeStream
        .format("delta")
        .outputMode("append")
        .option(
            "checkpointLocation",
            "checkpoints/silver_orders"
        )
        .start("delta/silver/orders")
)

query.awaitTermination()