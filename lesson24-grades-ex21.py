import pandas as pd

fileName="grades.csv"

df=pd.read_csv(fileName)
#print(df.columns)

##class_1=df[df['Class']=='יא-1']
mylst=['Math_Grade','English_Grade','Hebrew_Grade']
##print('נתוני כיתה יא-1')
##print(class_1.groupby('Gender')[mylst].mean())
##
##class_2=df[df['Class']=='יא-2']
##print('\n','נתוני כיתה יא-2')
##print(class_2.groupby('Gender')[mylst].mean())
##
##class_3=df[df['Class']=='יא-3']
##print('\n','נתוני כיתה יא-3')
print(df.groupby(['Gender','Class'])[mylst].mean())
