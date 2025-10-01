import requests
from bs4 import BeautifulSoup
import re
import pandas as pd
import matplotlib.pyplot as plt
import os

DATA_DIR = r"C:\Users\Geeks2_PC8\OneDrive - Geeks4learning\Documents\SOFTWARE DEVELOPER PM TASKS\Practical Module 3 Tasks\Keamogetswe Moeketsi PM-03 Practical Task\Webscraper\Data"
VIS_DIR = r"C:\Users\Geeks2_PC8\OneDrive - Geeks4learning\Documents\SOFTWARE DEVELOPER PM TASKS\Practical Module 3 Tasks\Keamogetswe Moeketsi PM-03 Practical Task\Webscraper\Visualization"

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(VIS_DIR, exist_ok=True)

base_url = "http://books.toscrape.com/catalogue/page-{}.html"
response = requests.get(base_url.format(1))
print("Status code:", response.status_code)
print(response.text[:300])

all_books = []
for page in range(1, 4):
    print(f"Scraping page {page}...")
    res = requests.get(base_url.format(page))
    soup = BeautifulSoup(res.text, "lxml")
    books = soup.select(".product_pod")
    for book in books:
        name = book.h3.a["title"]
        price = book.select_one(".price_color").text
        rating = book.p["class"][1]
        all_books.append({"name": name, "price": price, "rating": rating})

print(f"Total books scraped: {len(all_books)}")

rating_dict = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
for book in all_books:
    price_match = re.search(r"£(\d+\.\d+)", book["price"])
    book["price"] = float(price_match.group(1)) if price_match else None
    book["rating"] = rating_dict.get(book["rating"], 0)

df = pd.DataFrame(all_books)
csv_path = os.path.join(DATA_DIR, "books.csv")
df.to_csv(csv_path, index=False)

print("\nPreview of scraped data:")
print(df.head())
print("\nSummary statistics:")
print(df.describe())

# Bar chart: average price per rating
avg_price = df.groupby("rating")["price"].mean()
plt.figure()
avg_price.plot(kind="bar", title="Average Price per Rating")
plt.xlabel("Rating (Stars)")
plt.ylabel("Average Price (£)")
plt.tight_layout()
bar_chart_path = os.path.join(VIS_DIR, "avg_price_per_rating.png")
plt.savefig(bar_chart_path)
plt.close()  # close the figure after saving

# Histogram: price distribution
plt.figure()
df["price"].plot(kind="hist", bins=10, title="Price Distribution")
plt.xlabel("Price (£)")
plt.tight_layout()
hist_chart_path = os.path.join(VIS_DIR, "price_distribution.png")
plt.savefig(hist_chart_path)
plt.close()  # close the figure after saving

print(f"\n✅ Done!")
print(f"- Data saved to: {csv_path}")
print(f"- Bar chart saved to: {bar_chart_path}")
print(f"- Histogram saved to: {hist_chart_path}")