import pandas as pd

fileName="grades.csv"

df=pd.read_csv(fileName)

print(df[df['Class']=='יא-1'])
