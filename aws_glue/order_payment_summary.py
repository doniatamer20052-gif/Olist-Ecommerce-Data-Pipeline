
import sys
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import sum, count, max

args = getResolvedOptions(sys.argv, ["JOB_NAME"])

sc = SparkContext.getOrCreate()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

job = Job(glueContext)
job.init(args["JOB_NAME"], args)

bucket = "ai-robotics-donia-2026-419054877029-us-east-1-an"

# Read payment data
payments = spark.read.parquet(
    f"s3://{bucket}/clean/olist_order_payments_dataset.parquet"
)

# Summarize payments for each order
payment_summary = payments.groupBy("order_id").agg(
    sum("payment_value").alias("total_payment_value"),
    count("payment_sequential").alias("payment_count"),
    max("payment_installments").alias("max_installments")
)

# Save summary table
payment_summary.write.mode("overwrite").parquet(
    f"s3://{bucket}/curated/order_payment_summary/"
)

print("Order payment summary created successfully")

job.commit()
