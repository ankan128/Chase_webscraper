import requests
from bs4 import BeautifulSoup

url = "https://creditcards.chase.com/a1/26Q3/sapphirepreferred?CELL=6H8X&AFFID=pngc6t7Ewoo-mH4heIMZ8cb0BUteI8OzhQ&pvid=644dc15080f146c598d4950758ee6df7&jp_cmp=cc/2091771/aff/3-10006079/na"

response = requests.get(url, timeout=30)

response.raise_for_status()

print("Status Code:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

for element in soup(["script", "style"]):
    element.decompose()

page_text = soup.get_text(separator="\n", strip=True)

with open("chase_page.txt", "w", encoding="utf-8") as file:
    file.write(page_text)

print("Scraping completed successfully!")
print("Extracted text saved to chase_page.txt")


