import requests
import json

url = "https://api.restful-api.dev/objects"

response = requests.get(url)

if response.status_code == 200:
    print("Status:", response.status_code)
    # print("URL:", response.url)
    # print("Encoding:", response.encoding)
    # print("Headers:", response.headers)
    # print("Text:", response.text)
    data = response.json()
    print(data[1]["name"])  

else:
    print(f"Error: {response.status_code}")