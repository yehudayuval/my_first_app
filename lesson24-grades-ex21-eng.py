import pandas as pd

fileName="grades-eng.csv"

df=pd.read_csv(fileName)

mylst=['Math_Grade','English_Grade','Hebrew_Grade']

print(df.groupby(['Class','Gender'])[mylst].mean())
