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


df_mensal = (
    df.set_index("data")[["entregadores_ativos","tempo_entrega_min"]]
    .resample("ME")
    .mean()
    .reset_index()
    .sort_values("data", ascending=True))
    #.assign(ROI=lambda x: x["receita"] / x["investimento_marketing"])




fig, ax1 = plt.subplots(figsize=(14, 5))

ax1.plot(
    df_mensal["data"],
    df_mensal["entregadores_ativos"],
    linestyle="-",
    color="blue",
    label ="entregadores_ativos"
)


#ax1.set_xlabel("Eixo X esquerda = investimento marketing, Eixo X direita = receita")


ax2 = ax1.twinx()

ax2.plot(df_mensal["data"],
          df_mensal["tempo_entrega_min"],
         linestyle="-", 
         color="green",
         label = "tempo de espera")


 


#ax3.plot(
    #df_mensal["data"],
    #df_mensal["entregadores_ativos"],
   # linestyle="--",
  #  color="red",
 #   label = "entregadores_ativos"
#)
linhas = ax1.get_lines() + ax2.get_lines()
rotulos = [linha.get_label() for linha in linhas]
ax1.legend(linhas, rotulos, loc="upper center", bbox_to_anchor=(0.5, 1.15), ncol=3)
plt.tight_layout()
plt.show()
