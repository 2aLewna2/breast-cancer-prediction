import pandas as pd
pd.set_option('display.max_columns',None)

data=pd.read_csv('data/raw/data.csv')

print(data.describe())

mask = data['concavity_mean'] == 0
columns = ['diagnosis', 'radius_mean', 'concavity_mean', 'concave points_mean']

print(data.loc[mask, columns])

# Zeros in concavity are real values (smooth cell outline), not missing data

print(data.duplicated().sum())
print(data['id'].duplicated().sum())
clean_data=data.drop(columns=['id','Unnamed: 32'])
print(clean_data.shape)
clean_data.to_csv('data/processed/clean_data.csv',index=False)