import pandas as pd
import matplotlib.pyplot as plt



df = pd.DataFrame({'Category': ['A', 'B', 'C', 'D'],
                   'Values': [23, 45, 56, 78]})
df.plot(kind='bar', x='Category', y='Values', title='Category Comparison')
plt.show()
