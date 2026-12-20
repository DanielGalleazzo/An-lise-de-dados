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

df["data"] = pd.to_datetime(df["data"])

df_corr = df[["tempo_entrega_min", "entregadores_ativos"]].dropna()

correlacao = df_corr["tempo_entrega_min"].corr(
    df_corr["entregadores_ativos"],
    method="pearson"
)

print(f"Correlacao de Pearson: {correlacao:.4f}")

fig, ax = plt.subplots(figsize=(10, 5))

ax.scatter(
    df["tempo_entrega_min"],
    df["entregadores_ativos"],
    alpha=0.7,
    color="blue"
)



ax.set_title(f"Tempo de entrega vs entregadores ativos (Pearson: {correlacao:.4f})")
ax.set_xlabel("Tempo de entrega (min)")
ax.set_ylabel("Entregadores ativos")
ax.grid(True, linestyle="--", alpha=0.4)

plt.tight_layout()
plt.show()
