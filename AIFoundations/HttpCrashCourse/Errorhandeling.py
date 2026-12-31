import requests

url = "https://httpbin.org/status/404"

try:
    response = requests.get(url, timeout=10)

    response.raise_for_status()

    print(response.json())

except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)

except requests.exceptions.ConnectionError:
    print("Connection failed!")

except requests.exceptions.Timeout:
    print("Request timed out!")

except requests.exceptions.RequestException as e:
    print("Request failed:", e)