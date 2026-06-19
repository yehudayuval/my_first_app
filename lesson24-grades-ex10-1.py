import pandas as pd

fileName="grades.csv"

df=pd.read_csv(fileName)

print(df.loc[(df['English_Grade']<60)|(df['Math_Grade']<60),['First_Name','Last_Name']])
