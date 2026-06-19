import pandas as pd

fileName="grades.csv"

df=pd.read_csv(fileName)

print(df[['First_Name','Last_Name']])
