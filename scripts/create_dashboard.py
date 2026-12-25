import pandas as pd
import matplotlib.pyplot as plt
import os

base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(base_path, "data", "clean")
dashboard_path = os.path.join(base_path, "dashboard")

os.makedirs(dashboard_path, exist_ok=True)

df = pd.read_csv(
    os.path.join(data_path, "olist_order_payments_dataset.csv")
)

payment_counts = df["payment_type"].value_counts()

plt.figure(figsize=(9, 6))
payment_counts.plot(kind="bar")

plt.title("Number of Payments by Payment Type")
plt.xlabel("Payment Type")
plt.ylabel("Number of Payments")
plt.xticks(rotation=45)
plt.tight_layout()

output_path = os.path.join(dashboard_path, "payments_by_type.png")
plt.savefig(output_path, dpi=300)
plt.close()

print("Payment chart created successfully!")
print(output_path)