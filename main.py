import pandas as pd

train = pd.read_csv("teen_phone_addiction_dataset.csv")
test = pd.read_csv("teen_phone_addiction_dataset.csv")

#print(train.head())
#print(train.info()) 
print(train.describe())