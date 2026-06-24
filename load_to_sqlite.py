from sqlalchemy import create_engine
import pandas as pd
import os

engine = create_engine("sqlite:///bluestock_mf.db")

processed_path = "data/processed"

for file in os.listdir(processed_path):

    if file.endswith(".csv"):

        filepath = os.path.join(processed_path, file)

        table_name = (
            file.replace("_clean.csv", "")
                .replace(".csv", "")
        )

        df = pd.read_csv(filepath)

        df.to_sql(
            table_name,
            engine,
            if_exists="replace",
            index=False
        )

        print(f"Loaded {table_name}: {len(df)} rows")

print("\nAll datasets loaded into SQLite.")