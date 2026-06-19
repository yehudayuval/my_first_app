import pandas as pd

fileName="grades.csv"

df=pd.read_csv(fileName)

print(df[(df['Gender']=='נקבה')&(df['Class']=='יא-2')])
