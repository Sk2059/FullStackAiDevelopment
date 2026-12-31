import requests 
import json

url = "https://httpbin.org/headers"

headers ={
    "User-Agent": "SK-AI-Application",
    "Accept": "application/json",
    "Authorization" : "Bearer my-token",
}

response = requests.get(url, headers=headers)

print("final URL:", response.url)
print("Status Code:", response.status_code) 
print(response.json())