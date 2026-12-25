
from pathlib import Path
import pandas as pd
import json

PROJECT_DIR = Path(__file__).resolve().parent.parent
CLEAN_DIR = PROJECT_DIR / "data" / "clean"

print("=" * 70)
print("OLIST DATA QUALITY VALIDATION")
print("=" * 70)

# Load datasets
customers = pd.read_csv(CLEAN_DIR / "olist_customers_dataset.csv")
orders = pd.read_csv(CLEAN_DIR / "olist_orders_dataset.csv")
items = pd.read_csv(CLEAN_DIR / "olist_order_items_dataset.csv")
products = pd.read_csv(CLEAN_DIR / "olist_products_dataset.csv")
sellers = pd.read_csv(CLEAN_DIR / "olist_sellers_dataset.csv")
payments = pd.read_csv(CLEAN_DIR / "olist_order_payments_dataset.csv")
reviews = pd.read_csv(CLEAN_DIR / "olist_order_reviews_dataset.csv")

results = []


def add_result(rule_name, passed, details):
    results.append({
        "rule": rule_name,
        "status": "PASS" if passed else "FAIL",
        "details": details
    })


# Rule 1: Customer primary key completeness
missing_customers = int(customers["customer_id"].isna().sum())
add_result(
    "Customer ID completeness",
    missing_customers == 0,
    f"Missing customer IDs: {missing_customers}"
)


# Rule 2: Order ID uniqueness
duplicate_orders = int(orders["order_id"].duplicated().sum())
add_result(
    "Order ID uniqueness",
    duplicate_orders == 0,
    f"Duplicate order IDs: {duplicate_orders}"
)


# Rule 3: Every order customer must exist in customers
invalid_customers = int(
    (~orders["customer_id"].isin(customers["customer_id"])).sum()
)
add_result(
    "Orders-Customers referential integrity",
    invalid_customers == 0,
    f"Orders with unknown customer IDs: {invalid_customers}"
)


# Rule 4: Every order item must reference an existing order
invalid_orders = int(
    (~items["order_id"].isin(orders["order_id"])).sum()
)
add_result(
    "Order Items-Orders referential integrity",
    invalid_orders == 0,
    f"Items with unknown order IDs: {invalid_orders}"
)


# Rule 5: Every order item must reference an existing product
invalid_products = int(
    (~items["product_id"].isin(products["product_id"])).sum()
)
add_result(
    "Order Items-Products referential integrity",
    invalid_products == 0,
    f"Items with unknown product IDs: {invalid_products}"
)


# Rule 6: Every order item must reference an existing seller
invalid_sellers = int(
    (~items["seller_id"].isin(sellers["seller_id"])).sum()
)
add_result(
    "Order Items-Sellers referential integrity",
    invalid_sellers == 0,
    f"Items with unknown seller IDs: {invalid_sellers}"
)


# Rule 7: Prices and freight values must not be negative
negative_prices = int((items["price"] < 0).sum())
negative_freight = int((items["freight_value"] < 0).sum())

non_negative_values = (
    negative_prices == 0 and negative_freight == 0
)

add_result(
    "Non-negative item prices and freight",
    non_negative_values,
    f"Negative prices: {negative_prices}; "
    f"Negative freight values: {negative_freight}"
)


# Rule 8: Review scores must be between 1 and 5
invalid_reviews = int(
    (~reviews["review_score"].between(1, 5)).sum()
)
add_result(
    "Review score range (1-5)",
    invalid_reviews == 0,
    f"Invalid review scores: {invalid_reviews}"
)


# Print results
for index, result in enumerate(results, start=1):
    print(f"\nRule {index}: {result['rule']}")
    print(f"Status: {result['status']}")
    print(f"Details: {result['details']}")


passed_count = sum(
    result["status"] == "PASS" for result in results
)

failed_count = len(results) - passed_count

report = {
    "total_rules": len(results),
    "passed_rules": passed_count,
    "failed_rules": failed_count,
    "results": results
}

report_path = CLEAN_DIR / "data_quality_report.json"

with open(report_path, "w", encoding="utf-8") as file:
    json.dump(report, file, indent=4, ensure_ascii=False)

print("\n" + "=" * 70)
print(f"Total rules: {len(results)}")
print(f"Passed: {passed_count}")
print(f"Failed: {failed_count}")
print(f"Report saved to: {report_path}")
print("=" * 70)
