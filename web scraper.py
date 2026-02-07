import requests
from bs4 import BeautifulSoup
import csv

# URL to scrape
URL = "https://quotes.toscrape.com"

# Send request
response = requests.get(URL)

# Check request success
if response.status_code != 200:
    print("Failed to fetch page")
    exit()

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Find all quote blocks
quotes = soup.find_all("div", class_="quote")

# Open CSV file
with open("quotes.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Quote", "Author", "Tags"])

    for quote in quotes:
        text = quote.find("span", class_="text")
        author = quote.find("small", class_="author")
        tags = quote.find_all("a", class_="tag")

        # Safe handling of missing tags
        quote_text = text.text if text else "N/A"
        author_name = author.text if author else "N/A"
        tag_list = ", ".join(tag.text for tag in tags) if tags else "N/A"

        writer.writerow([quote_text, author_name, tag_list])

print("Scraping completed. Data saved to quotes.csv")
