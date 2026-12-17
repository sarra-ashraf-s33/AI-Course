import json
import requests

url = "https://open.er-api.com/v6/latest/EGP"

response = requests.get(url, timeout=10)
response.raise_for_status()

data = response.json()

print(json.dumps(data,indent = 4))


print(data["rates"]["EUR"])