import requests
from httplib2.auth import params
from joblib.testing import param

url = "https://127.0.0.1:8000/post/"

params = {
    "offset": "10"
}
response = requests.get(url = url, params = params)
print(response.url)
