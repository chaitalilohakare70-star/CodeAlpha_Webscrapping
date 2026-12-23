import requests
from bs4 import BeautifulSoup
import csv

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

book_data = []

ratings = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

for page in range(1, 51):

    url = base_url.format(page)
    response = requests.get(url, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:

        name = book.find("h3").find("a").get("title")
        price = book.find("p", class_="price_color").get_text(strip=True)
        rating_text = book.find("p", class_="star-rating")["class"][1]
        rating = ratings.get(rating_text, 0)
        availability = book.find("p", class_="instock availability").get_text(strip=True)

        book_data.append({
            "Book Name": name,
            "Price": price,
            "Rating": rating,
            "Availability": availability
        })

print("First 5 Book Names:")

for book in book_data[:5]:
    print(book["Book Name"])

with open("books_data.csv", "w", newline="", encoding="utf-8-sig") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["Book Name", "Price", "Rating", "Availability"]
    )

    writer.writeheader()
    writer.writerows(book_data)

print("Total Books Extracted:", len(book_data))
print("CSV file successfully updated!")