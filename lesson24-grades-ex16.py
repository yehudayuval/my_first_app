import pandas as pd

fileName="grades.csv"

df=pd.read_csv(fileName)

df['Total_Units']=df['Math_Units']+df['English_Units']+df['Hebrew_Units']
print(df[['First_Name','Last_Name','Total_Units']])
