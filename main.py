import pandas as pd
import matplotlib.pyplot as plt

addiction = pd.read_csv("teen_phone_addiction_dataset.csv")

#print(addiction.head())
#print(addiction.info())
#print(addiction.describe())

addiction.plot.scatter(x='Academic_Performance', y='Addiction_Level', color='blue', alpha=0.5, edgecolor='w', figsize=(10, 6))
plt.title('Teen Phone Addiction: Academic Performance vs Addiction Level')
plt.xlabel('Academic Performance')
plt.ylabel('Addiction Level')
plt.show()