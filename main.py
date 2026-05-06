import os

import pandas as pd
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://books.toscrape.com/")
LIMIT = int(os.getenv("LIMIT", "10"))

def rating_to_number(rating: str) -> int:
    ratings = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5,
    }

    return ratings.get(rating, 0)


def main() -> None:
    response = requests.get(BASE_URL, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    products = []

    for card in soup.select("article.product_pod")[:LIMIT]:
        title = card.select_one("h3 a")["title"]
        price = card.select_one(".price_color").get_text(strip=True)
        rating = card.select_one("p.star-rating")["class"][-1]

        products.append(
    {
        "title": title,
        "price": price,
        "rating": rating,
        "rating_number": rating_to_number(rating),
    }
)

    df = pd.DataFrame(products)

    print(df)

    df.to_csv("products.csv", index=False, encoding="utf-8-sig")


if __name__ == "__main__":
    main()
