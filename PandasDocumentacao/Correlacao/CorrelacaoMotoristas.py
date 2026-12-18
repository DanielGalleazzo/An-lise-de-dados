#https://docs.google.com/presentation/d/140bOH6KY4viSh0QKoBGMrZMG6ECJmmEaVeTpbYJJxhQ/edit?slide=id.h74618f7286e06a1a_0_0#slide=id.h74618f7286e06a1a_0_0
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import polars as pl

df = pd.read_csv(
    "PandasDocumentacao/Correlacao/CorData.csv",
    sep=",",
    low_memory=False,
    encoding="utf-8-sig",
)
print(df.head())

df["data"] = pd.to_datetime(df["data"])

fig, ax = plt.subplots(figsize=(10, 5))
ax.scatter(
    df["tempo_entrega_min"],  
    df["entregadores_ativos"],                 
    alpha=0.7,                    
    color="blue"
)
ax.set_title("Tempo de entrega vs entregadores ativos")
ax.set_xlabel("Tempo")
ax.set_ylabel("Entregadores")
ax.grid(True, linestyle="--", alpha=0.4)

plt.tight_layout()
plt.show()