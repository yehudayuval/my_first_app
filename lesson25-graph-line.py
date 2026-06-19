import pandas as pd
import matplotlib.pyplot as plt


df = pd.DataFrame({'Year': [2018, 2019, 2020, 2021, 2022],
                   'Sales': [100, 250, 380, 400, 500]})
df.set_index('Year').plot(kind='line', title='Sales Over Time')
plt.show()
