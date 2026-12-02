# This code sample uses the 'requests' library:
# http://docs.python-requests.org
import requests
from requests.auth import HTTPBasicAuth
import json

url = "https://somedev.atlassian.net/rest/api/3/project"

API_T = "ATATT3xFfGF0cueTLA2vj3nkAUFKT-CrZ0ebojhvByetqABxq8jkS5rLSJoyH58Y7FGXK-pWcIVT21feAqwFrr4pdXIrUE4v9SIHu5I2WG-0pDqL6InYFHD565c1j19UpTdR9AFPzR6YeQgCcgpND9CWne9-u7b0A7YEa90FHo-565-a1SFoMz4=6592AB00"

auth = HTTPBasicAuth("acharjeesomenath@gmail.com", API_T)

headers = {
  "Accept": "application/json"
}

response = requests.request(
   "GET",
   url,
   headers=headers,
   auth=auth
)

print(str(json.dumps(json.loads(response.text), sort_keys=True, indent=4, separators=(",", ": "))))

   