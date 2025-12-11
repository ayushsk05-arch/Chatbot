import requests
from bs4 import BeautifulSoup

def scrape_netherlands():
    url = "https://english.ncsc.nl"
    html = requests.get(url).text
    soup = BeautifulSoup(html, "html.parser")

    items = [h.get_text(strip=True) for h in soup.find_all("h3")]

    return items[:5]
