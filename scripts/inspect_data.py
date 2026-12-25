
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"

for file_path in sorted(RAW_DIR.glob("*.csv")):
    df = pd.read_csv(file_path)

    print("\n" + "=" * 65)
    print("FILE:", file_path.name)
    print("=" * 65)

    print("\nColumn names and data types:")
    print(df.dtypes.to_string())

    missing = df.isnull().sum()
    missing = missing[missing > 0]

    print("\nMissing values by column:")
    if missing.empty:
        print("No missing values")
    else:
        print(missing.to_string())

    print("\nExact duplicate rows:", df.duplicated().sum())
