from urllib.request import urlopen
from bs4 import BeautifulSoup

# URL for newegg desktop video cards
search_url = 'https://www.newegg.com/Desktop-Graphics-Cards/SubCategory/ID-48?Tid=7709'

# Request url and read HTML content
response = urlopen(search_url)
html = response.read()
response.close()

# Parse HTML content with BeautifulSoup
soup = BeautifulSoup(html, 'html.parser')

# Get all item containers holding the info we want
containers = soup.find_all('div', class_='item-container')

# Pull out relevant information from the HTML
csv_strings = []
for container in containers:
    brand = container.find(class_='item-brand').img.get('title')
    title = container.find(class_='item-title').string
    price = container.find(
        class_='item-action').find(class_='price').find(class_='price-current').strong.string

    # Replace commas in the info pulled out so we don't mess up our csv
    csv_strings.append(
        f"{brand.replace(',', '')}, {title.replace(',', '')}, {price.replace(',', '')}")

# Write content to CSV file
with open('graphics_cards.csv', 'w') as f:
    f.write('Brand, Title, Price\n')
    f.write('\n'.join(csv_strings))
