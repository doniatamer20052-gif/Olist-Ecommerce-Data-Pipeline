
import sys
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import current_timestamp

args = getResolvedOptions(sys.argv, ["JOB_NAME"])

sc = SparkContext.getOrCreate()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

job = Job(glueContext)
job.init(args["JOB_NAME"], args)

bucket = "ai-robotics-donia-2026-419054877029-us-east-1-an"

datasets = [
    "olist_customers_dataset",
    "olist_geolocation_dataset",
    "olist_order_items_dataset",
    "olist_order_payments_dataset",
    "olist_order_reviews_dataset",
    "olist_orders_dataset",
    "olist_products_dataset",
    "olist_sellers_dataset",
    "product_category_name_translation"
]

for dataset in datasets:
    input_path = f"s3://{bucket}/clean/{dataset}.parquet"
    output_path = f"s3://{bucket}/curated/{dataset}/"

    print(f"Processing: {dataset}")

    df = spark.read.parquet(input_path)

    cleaned_df = (
        df.dropDuplicates()
          .withColumn("processed_at", current_timestamp())
    )

    cleaned_df.write.mode("overwrite").parquet(output_path)

    print(f"Successfully processed: {dataset}")

job.commit()
