import requests
from bs4 import BeautifulSoup
import csv

def Extract(url):
    response = requests.get(url).content

    soup = BeautifulSoup(response, "lxml")

    # Sare h2 tags find karo
    h = soup.find_all("h2")

    content = [tag.text.strip() for tag in h]

    with open("wiki.csv", "w", newline='', encoding='utf-8') as csv_file:
        csv_write = csv.writer(csv_file)
        csv_write.writerow(content)

    print("Data saved successfully!")

Extract("https://en.wikipedia.org/wiki/Main_Page")