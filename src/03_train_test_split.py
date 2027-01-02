from sklearn.model_selection import train_test_split
import pandas as pd


clean_data=pd.read_csv('data/processed/clean_data.csv')

train,test=train_test_split(clean_data,test_size=0.2,random_state=42,stratify=clean_data['diagnosis'])
print(train.shape,test.shape)
train.to_csv('data/processed/train.csv',index=False)
test.to_csv('data/processed/test.csv',index=False)
