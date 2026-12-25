
from pathlib import Path
import pandas as pd
import json

# Project directories
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"
CLEAN_DIR = PROJECT_DIR / "data" / "clean"

CLEAN_DIR.mkdir(parents=True, exist_ok=True)

report = {}

print("=" * 65)
print("OLIST DATA CLEANING")
print("=" * 65)


def clean_file(filename, cleaning_function=None):
    input_path = RAW_DIR / filename
    output_path = CLEAN_DIR / filename

    df = pd.read_csv(input_path)

    original_rows = len(df)
    original_missing = int(df.isnull().sum().sum())
    original_duplicates = int(df.duplicated().sum())

    if cleaning_function:
        df = cleaning_function(df)

    final_rows = len(df)
    final_missing = int(df.isnull().sum().sum())
    final_duplicates = int(df.duplicated().sum())

    df.to_csv(output_path, index=False)

    report[filename] = {
        "rows_before": original_rows,
        "rows_after": final_rows,
        "rows_removed": original_rows - final_rows,
        "missing_before": original_missing,
        "missing_after": final_missing,
        "duplicates_before": original_duplicates,
        "duplicates_after": final_duplicates
    }

    print(f"\nFile: {filename}")
    print(f"Rows before: {original_rows:,}")
    print(f"Rows after: {final_rows:,}")
    print(f"Rows removed: {original_rows - final_rows:,}")
    print(f"Missing values before: {original_missing:,}")
    print(f"Missing values after: {final_missing:,}")


# 1. Customers: keep valid original records
clean_file("olist_customers_dataset.csv")


# 2. Geolocation: remove exact duplicate rows
def clean_geolocation(df):
    return df.drop_duplicates().copy()

clean_file(
    "olist_geolocation_dataset.csv",
    clean_geolocation
)


# 3. Order items: preserve original transaction details
clean_file("olist_order_items_dataset.csv")


# 4. Payments: preserve original payment details
clean_file("olist_order_payments_dataset.csv")


# 5. Reviews: replace missing optional comments
def clean_reviews(df):
    df = df.copy()

    text_columns = [
        "review_comment_title",
        "review_comment_message"
    ]

    for column in text_columns:
        df[column] = df[column].fillna("No comment")

    return df

clean_file(
    "olist_order_reviews_dataset.csv",
    clean_reviews
)


# 6. Orders: preserve missing dates
# Missing delivery dates can be valid for undelivered orders.
clean_file("olist_orders_dataset.csv")


# 7. Products: identify missing categories
# Keep unknown numerical specifications as null.
def clean_products(df):
    df = df.copy()
    df["product_category_name"] = (
        df["product_category_name"].fillna("Unknown")
    )
    return df

clean_file(
    "olist_products_dataset.csv",
    clean_products
)


# 8. Sellers: preserve valid original records
clean_file("olist_sellers_dataset.csv")


# 9. Category translation: preserve original mapping
clean_file("product_category_name_translation.csv")


# Save cleaning report
report_path = CLEAN_DIR / "cleaning_report.json"

with open(report_path, "w", encoding="utf-8") as file:
    json.dump(report, file, indent=4, ensure_ascii=False)


print("\n" + "=" * 65)
print("DATA CLEANING COMPLETED SUCCESSFULLY")
print(f"Clean files saved in: {CLEAN_DIR}")
print(f"Report saved in: {report_path}")
print("=" * 65)
