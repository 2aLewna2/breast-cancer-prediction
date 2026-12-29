import requests
import zipfile

path='kaggle_token.txt'

with open(path,'r',encoding="UTF-8") as f:
    token=f.read().strip()

print('Token loaded:', token.startswith('KGAT_'))

headers={
    'Authorization':'Bearer '+token
}

url = "https://www.kaggle.com/api/v1/datasets/download/uciml/breast-cancer-wisconsin-data"

response=requests.get(url,headers=headers)
print(response.status_code)

zip_path='data/raw/breast_cancer.zip'

if response.status_code==200:
    with open(zip_path,'wb') as f:
        f.write(response.content)
    print('File saved.')

    with zipfile.ZipFile(zip_path,'r') as z:
        z.extractall('data/raw')
    print('File unzipped.')
else:
    print('Download failed:', response.status_code, response.text)





    
    