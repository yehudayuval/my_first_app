import pandas as pd
import matplotlib.pyplot as plt

fileName="grades.csv"

df=pd.read_csv(fileName)

df_math=df[df['Math_Grade']>=80]

df_math.value_counts('Class' ).plot(kind='bar',title='Number of student in class')
plt.show()
