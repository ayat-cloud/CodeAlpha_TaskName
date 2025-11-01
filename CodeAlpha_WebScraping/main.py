# CodeAlpha Task 1 - Web Scraping
# Author:ferhouh kenza samiha ayat
# Internship: CodeAlpha Data Analytics

import requests
from bs4 import BeautifulSoup
import pandas as pd

# Target website
url = "https://books.toscrape.com/"

# Fetch the page content
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Extract data
titles = [book.h3.a["title"] for book in soup.find_all("article", class_="product_pod")]
prices = [price.text for price in soup.find_all("p", class_="price_color")]

# Create a DataFrame
data = pd.DataFrame({
    "Title": titles,
    "Price": prices
})

# Save the data
data.to_csv("data.csv", index=False)
print(" Data scraped and saved to data.csv successfully!")
