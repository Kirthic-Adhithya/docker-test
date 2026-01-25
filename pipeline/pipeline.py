import sys
import pyarrow as pa
import pandas as pd

print(sys.argv)
month = sys.argv[1]

df = pd.DataFrame({
    "day": [1, 2],
    "passengers": [3, 4]
    })

df["month"] = month
print(df.head())

df.to_parquet(f"output_{month}.parquet")