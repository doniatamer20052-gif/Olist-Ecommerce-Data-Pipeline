\# Olist E-Commerce Data Engineering Project



\## Project Overview

This project builds a data engineering pipeline using the Brazilian Olist E-Commerce dataset on Amazon Web Services (AWS).



The pipeline processes raw e-commerce data, applies data cleaning and transformation, and organizes the data into curated datasets for analysis.



\## Dataset

The project uses nine related CSV datasets from the Olist Brazilian E-Commerce dataset, including:

\- Customers

\- Orders

\- Order Items

\- Products

\- Sellers

\- Payments

\- Reviews

\- Geolocation

\- Product Category Translation



\## Technologies Used

\- Amazon S3

\- AWS Glue

\- AWS Glue Data Catalog

\- AWS Glue Workflows

\- Amazon Athena

\- Python

\- Pandas

\- PyArrow

\- Parquet

\- SQL



\## Project Architecture

The pipeline follows three main storage zones:



1\. \*\*Raw Zone:\*\* Stores the original CSV files.

2\. \*\*Clean Zone:\*\* Stores cleaned and converted Parquet files.

3\. \*\*Curated Zone:\*\* Stores transformed datasets for analysis.



\## ETL Jobs

Three AWS Glue jobs were developed:



1\. `olist\_cleaning\_job`: Processes and transforms the cleaned datasets.

2\. `olist\_warehouse\_job`: Builds customer and product dimensions and the order items fact table.

3\. `order\_payment\_summary`: Aggregates payment information by order.



An AWS Glue Workflow orchestrates the jobs in sequence.



\## Data Quality

Eight data quality checks were implemented locally to validate:

\- Customer ID completeness.

\- Order ID uniqueness.

\- Referential integrity between related tables.

\- Non-negative prices and freight values.

\- Valid review scores.



All eight validation checks passed.



\## Data Warehouse

The curated data includes:

\- Dimension: Customers.

\- Dimension: Products.

\- Fact: Order Items.



\## SQL Analysis

Five SQL queries were prepared and saved in Amazon Athena to analyze:

\- Orders by status.

\- Customers by state.

\- Highest-value orders.

\- Review score distribution.

\- Best-selling product categories.



\## Dashboard

Two visualizations were created:

\- Orders by Status.

\- Payments by Type.



\## Performance Comparison

The `olist\_cleaning\_job` was executed using two worker configurations:

\- 2 workers.

\- 5 workers.



The execution times were recorded and compared.



\## Project Structure

\- `aws\_glue/`: AWS Glue job scripts.

\- `data/`: Raw, clean, and curated datasets.

\- `scripts/`: Python scripts for cleaning, validation, conversion, and dashboard creation.

\- `sql/`: SQL analysis queries.

\- `dashboard/`: Generated charts.

\- `screenshots/`: Project evidence.

\- `documentation/`: Supporting documentation.



\## Conclusion

This project demonstrates an end-to-end data engineering workflow using AWS services, including data ingestion, cleaning, transformation, orchestration, data warehousing, and SQL-based analysis.

