
import requests
from bs4 import BeautifulSoup

def scrape_quotes():

    url = "https://quotes.toscrape.com/"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        quotes = soup.find_all("div", class_="quote")

        if not quotes:
            print("No data found!")
            return

        print("\n===== SCRAPED QUOTES =====")

        for i, quote in enumerate(quotes, start=1):

            text = quote.find("span", class_="text").get_text(strip=True)
            author = quote.find("small", class_="author").get_text(strip=True)

            tags = quote.find_all("a", class_="tag")
            tag_names = [tag.get_text(strip=True) for tag in tags]

            print("\nQuote:", i)
            print("Text:", text)
            print("Author:", author)
            print("Tags:", ", ".join(tag_names))

    except requests.exceptions.RequestException as e:
        print("Website connection error:", e)

    except Exception as e:
        print("An error occurred:", e)


# Main menu
while True:

    print("\n===== WEB SCRAPING APPLICATION =====")
    print("1. Scrape Quotes")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        scrape_quotes()

    elif choice == '2':
        print("Thank you for using Web Scraping Application!")
        break

    else:
        print("Invalid choice! Please try again.")

