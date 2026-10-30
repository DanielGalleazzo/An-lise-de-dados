#arquivo csv é muito grande, vou ter que fazer os commits sem colocar o arquivo


import pandas as pd
import numpy as np
import matplotlib as pl


df = pd.read_csv(
 'bweb_2t_SP_261020260742.csv',
 sep=';',
 encoding='latin-1'
)
#print(df.head)

somapt = df.loc[df["NR_PARTIDO"] == 13,"QT_VOTOS"].sum()
somapl = df.loc[df["NR_PARTIDO"] == 22,"QT_VOTOS"].sum()
total = somapt + somapl
print(somapt)
print(somapl)
print(total)