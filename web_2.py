import requests

url = "https://html-assignment4-lake.vercel.app/"

response = requests.get(url = url)

print(type(response.text))