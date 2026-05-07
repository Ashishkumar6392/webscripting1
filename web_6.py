import requests
from bs4 import BeautifulSoup
import re
import os

user = input("Enter image name: ")

headers = {
    "User-Agent": "Mozilla/5.0"
}

url = f"https://www.bing.com/images/search?q={user}"

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

images = []

for tag in soup.find_all("a", class_="iusc"):

    data = tag.get("m")

    if data:

        match = re.search(r'"murl":"(.*?)"', data)

        if match:
            images.append(match.group(1))

print("Total images:", len(images))

no_of_images = int(input("How many images download: "))

if not os.path.exists(user):
    os.mkdir(user)

for i, image_url in enumerate(images[:no_of_images]):

    try:
        img_data = requests.get(image_url, headers=headers).content

        with open(f"{user}/{user}_{i}.jpg", "wb") as file:
            file.write(img_data)

        print(f"Downloaded {i+1}")

    except:
        print("Failed")
