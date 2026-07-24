from pyspark.sql import SparkSession
from pyspark.sql.functions import sum
from delta import configure_spark_with_delta_pip

builder = (
    SparkSession.builder
    .appName("GoldLayer")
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

silver_df = (
    spark.read.format("delta")
    .load("delta/silver/orders")
)

revenue_by_category = (
    silver_df
    .groupBy("category")
    .agg(sum("total_amount").alias("total_revenue"))
)

revenue_by_category.show(truncate=False)

revenue_by_category.write.format("delta") \
    .mode("overwrite") \
    .save("delta/gold/revenue_by_category")