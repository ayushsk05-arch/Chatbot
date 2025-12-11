import requests
from bs4 import BeautifulSoup

def scrape_uae():
    url = "https://u.ae/en/information-and-services/justice-safety-and-the-law/cyber-safety-and-digital-security"
    html = requests.get(url).text
    soup = BeautifulSoup(html, "html.parser")

    headings = [h.get_text(strip=True) for h in soup.find_all("h2")]

    return headings[:5]
