import requests

base_url = "https://httpbin.org"

#get request
get_response = requests.get(f"{base_url}/get")

# POST request
post_response = requests.post(
    f"{base_url}/post",
    json={"name": "SK", "role": "AI Engineer"}
)


# PUT request
put_response = requests.put(
    f"{base_url}/put",
    json={"name": "SK", "role": "Backend Developer"}
)

# PATCH request
patch_response = requests.patch(
    f"{base_url}/patch",
    json={"role": "AI Engineer"}
)

# DELETE request
delete_response = requests.delete(f"{base_url}/delete")

print("GET:", get_response.status_code)
print("POST:", post_response.status_code)
print("PUT:", put_response.status_code)
print("PATCH:", patch_response.status_code)
print("DELETE:", delete_response.status_code)