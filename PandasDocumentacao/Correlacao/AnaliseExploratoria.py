import pandas as pd
import numpy as np
import polars as pl
import matplotlib.pyplot as plt

df = pd.read_csv(
  'PandasDocumentacao/Correlacao/CorData.csv',
    sep=',',
    low_memory=False,
    encoding="utf-8-sig"
)
print(df.head())

df["data"] = pd.to_datetime(df["data"])

df_agrupado = (
    df.groupby("data", as_index=False)["investimento_marketing"].sum()
)
plt.figure(figsize=(14, 5))
plt.plot(
    df_agrupado["data"],
    df_agrupado["investimento_marketing"],
    linestyle="-",
    color="blue"
)

plt.tight_layout()

plt.show()