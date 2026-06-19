import pandas as pd
import matplotlib.pyplot as plt



df = pd.Series([30, 20, 50,10], index=['A', 'B', 'C','D'])
df.plot(kind='pie', autopct='%1.1f%%', title='Pie Chart Example')
plt.show()
