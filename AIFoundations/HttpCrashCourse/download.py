import requests

url = "https://httpbin.org/image/png"

response = requests.get(url, timeout=15)

if response.status_code == 200:
    with open("downloaded_image.png", "wb") as file:
        file.write(response.content)

    print("Image downloaded successfully!")

else:
    print("Download failed:", response.status_code)