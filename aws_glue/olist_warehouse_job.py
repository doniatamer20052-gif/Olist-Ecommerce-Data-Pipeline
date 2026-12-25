
import sys
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

args = getResolvedOptions(sys.argv, ["JOB_NAME"])

sc = SparkContext.getOrCreate()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

job = Job(glueContext)
job.init(args["JOB_NAME"], args)

bucket = "ai-robotics-donia-2026-419054877029-us-east-1-an"

# Read cleaned datasets
customers = spark.read.parquet(
    f"s3://{bucket}/clean/olist_customers_dataset.parquet"
)

products = spark.read.parquet(
    f"s3://{bucket}/clean/olist_products_dataset.parquet"
)

orders = spark.read.parquet(
    f"s3://{bucket}/clean/olist_orders_dataset.parquet"
)

items = spark.read.parquet(
    f"s3://{bucket}/clean/olist_order_items_dataset.parquet"
)

# Dimension 1: Customers
dim_customers = customers.select(
    "customer_id",
    "customer_unique_id",
    "customer_city",
    "customer_state"
).dropDuplicates(["customer_id"])

dim_customers.write.mode("overwrite").parquet(
    f"s3://{bucket}/curated/dim_customers/"
)

# Dimension 2: Products
dim_products = products.select(
    "product_id",
    "product_category_name",
    "product_name_lenght",
    "product_description_lenght"
).dropDuplicates(["product_id"])

dim_products.write.mode("overwrite").parquet(
    f"s3://{bucket}/curated/dim_products/"
)

# Fact table: Order Items
fact_order_items = (
    items.join(orders, "order_id", "inner")
    .select(
        "order_id",
        "order_item_id",
        "customer_id",
        "product_id",
        "seller_id",
        "order_status",
        "order_purchase_timestamp",
        "price",
        "freight_value"
    )
)

fact_order_items.write.mode("overwrite").parquet(
    f"s3://{bucket}/curated/fact_order_items/"
)

print("Warehouse tables created successfully")

job.commit()
