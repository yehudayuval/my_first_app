import pandas as pd
import matplotlib.pyplot as plt



data = {'marks': [58, 85, 82, 100, 84, 95, 80, 75, 78, 82, 67, 68, 76]}
df = pd.DataFrame(data)
df['marks'].plot(kind='hist', bins=5, title='Math test')
plt.show()
