import requests
from bs4 import BeautifulSoup


class PriceTracer:

    def __init__(self, url, target_price):
        self.url = url
        self.target_price = target_price
        self.headers = {"User-Agent": "Mozilla/5.0"}

    def get_soup(self):
        try:
            response = requests.get(self.url, headers=self.headers)

            if response.status_code != 200:
                print("Failed to fetch page - check URL")
                return None

            return BeautifulSoup(response.text, "lxml")

        except:
            print("Network error - failed to load page")
            return None

    def product_title(self):
        soup = self.get_soup()

        if soup is None:
            return None

        title = soup.find("h1")

        if title:
            return title.text.strip()

        return None

    def product_price(self):
        soup = self.get_soup()

        if soup is None:
            return None

        price = soup.find("p", class_="price_color")

        if price:
            price_text = price.text.strip()
            price_text = price_text.replace("£", "")
            price_text = price_text.replace("Â", "")
            return float(price_text)

        return None

    def check_price(self):
        title = self.product_title()
        current_price = self.product_price()

        print("Product Title:", title)
        print("Current Price:", current_price)
        print("Target Price:", self.target_price)

        if current_price is None:
            print("Result: Price not found")
        elif current_price <= self.target_price:
            print("Result: Price is below target price")
        else:
            print("Result: Price is still above target price")


url = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
target_price = 60.00

device = PriceTracer(url, target_price)
device.check_price()

