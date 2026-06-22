import pandas as pd
import os

DATA_PATH = "data/raw"

files = [f for f in os.listdir(DATA_PATH) if f.endswith(".csv")]

print(f"\nFound {len(files)} CSV files\n")

for file in files:
    print("\n" + "="*80)
    print(f"FILE: {file}")
    print("="*80)

    try:
        path = os.path.join(DATA_PATH, file)

        df = pd.read_csv(path)

        print("\nShape:")
        print(df.shape)

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())

        print("\nMissing Values:")
        print(df.isnull().sum())

    except Exception as e:
        print(f"Error loading {file}: {e}")