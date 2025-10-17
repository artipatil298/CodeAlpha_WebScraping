# Web Scraping Project - CodeAlpha


import requests
from bs4 import BeautifulSoup
import pandas as pd


base_url = "http://quotes.toscrape.com/page/{}/"  # {} will be replaced by page numbers
all_quotes = []
all_authors = []


for page in range(1, 11):  
    print(f"Scraping page {page}...")
    
    response = requests.get(base_url.format(page))
    
   
    if response.status_code != 200:
        print("No more pages to scrape.")
        break
    
  
    soup = BeautifulSoup(response.text, 'html.parser')
    
    for quote_block in soup.find_all('div', class_='quote'):
        text = quote_block.find('span', class_='text').get_text()     # Quote text
        author = quote_block.find('small', class_='author').get_text()  # Author name
        all_quotes.append(text)
        all_authors.append(author)


df = pd.DataFrame({
    'Quote': all_quotes,
    'Author': all_authors
})

df.to_csv('quotes_dataset.csv', index=False)
print("Scraping completed! Data saved to 'quotes_dataset.csv'")
