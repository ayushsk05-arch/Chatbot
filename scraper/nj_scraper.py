import requests
from bs4 import BeautifulSoup

def scrape_newjersey():
    url = "https://www.cyber.nj.gov"
    html = requests.get(url).text
    soup = BeautifulSoup(html, "html.parser")

    items = [h.get_text(strip=True) for h in soup.find_all("h2")]

    return items[:5]
