import requests

session = requests.Session()

# Set a cookie
session.cookies.set("username", "SK")

# First request
response1 = session.get("https://httpbin.org/cookies")

print("First response:")
print(response1.json())

# Update cookie
session.cookies.set("username", "Sabinam")

# Second request
response2 = session.get("https://httpbin.org/cookies")

print("\nSecond response:")
print(response2.json())