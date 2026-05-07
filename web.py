import requests
url = "https://html-assignment4-lake.vercel.app/ak.jpeg"

user = {
    "User-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36 Edg/147.0.0.0"
}

response = requests.get(url = url, headers = user)
pic = response.content
f = open("ak.jpeg", "wb")

f.write(pic)