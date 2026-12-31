import requests

url = "https://jsonplaceholder.typicode.com/posts"

#defining query parameters
params = {"userId" : 1}

response = requests.get(url,params=params)

print("final URL:", response.url)
print("Status Code:", response.status_code)

posts = response.json()
print("......")
for post in posts:
    print(f"Post: {post['title']}")

    