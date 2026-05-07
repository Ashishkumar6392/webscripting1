import requests
from bs4 import BeautifulSoup
import time


class PriceTracker:

    def __init__(self, url):

        self.url = url

        self.headers = {
            "User-Agent": "Mozilla/5.0"
        }

    def get_soup(self):

        response = requests.get(
            self.url,
            headers=self.headers
        )

        soup = BeautifulSoup(
            response.text,
            "lxml"
        )

        return soup

    def product_title(self):

        soup = self.get_soup()

        title = soup.find(
            "span",
            {"id": "productTitle"}
        )

        if title:
            return title.text.strip()

        return "Title Not Found"

    def product_price(self):

        soup = self.get_soup()

        price = soup.find(
            "span",
            {"class": "a-price-whole"}
        )

        if price:
            return price.text.strip()

        return "Price Not Found"

    def track_price(self):

        while True:

            print("\nChecking Price...\n")

            print("Product:")
            print(self.product_title())

            print("\nPrice:")
            print(self.product_price())

            print("\n----------------------")

            # 10 second wait
            time.sleep(10)


device = PriceTracker(
    "https://www.amazon.in/dp/B0FNWQMRVX/"
)

device.track_price()

print(device.product_title())


print(device.product_price())

