
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

CLEAN_DIR = PROJECT_DIR / "data" / "clean"
CURATED_DIR = PROJECT_DIR / "data" / "curated"

CURATED_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 65)
print("OLIST CSV TO PARQUET CONVERSION")
print("=" * 65)

for csv_file in sorted(CLEAN_DIR.glob("*.csv")):
    try:
        df = pd.read_csv(csv_file)

        parquet_file = CURATED_DIR / (
            csv_file.stem + ".parquet"
        )

        df.to_parquet(
            parquet_file,
            engine="pyarrow",
            index=False
        )

        print(f"\nConverted: {csv_file.name}")
        print(f"Rows: {len(df):,}")
        print(f"Columns: {len(df.columns)}")
        print(f"Saved: {parquet_file.name}")

    except Exception as error:
        print(f"\nERROR: {csv_file.name}")
        print(error)

print("\n" + "=" * 65)
print("CONVERSION COMPLETED")
print("=" * 65)
