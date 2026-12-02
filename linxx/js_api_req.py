import requests
import json

url = "http://127.0.0.1:8000/openapi.json"

res = requests.get(url)

data = res.json()
#print(data)




df = []
for i,j in data.items():
   if j is not None:
     # if isinstance(j, dict) and 'openapi' in j:
        # print(j['openapi'])
     # elif isinstance(j, str) and 'openapi' in j:
         print(f'found in text: {j}{0}')
#print(df)