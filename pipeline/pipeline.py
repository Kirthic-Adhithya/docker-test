import sys
import pyarrow as pa
import pandas as pd

print(sys.argv)
month = sys.argv[1]

df = pd.DataFrame({
    "day": [1, 2],
    "passengers": [3, 4]
    })
print(df.head())

df["month"] = month

df.to_parquet(f"output_{month}.parquet")