import json
from scraper.uae_scraper import scrape_uae
from scraper.nl_scraper import scrape_netherlands
from scraper.nj_scraper import scrape_newjersey
from utils.validator import is_allowed
from ai.ai_client import ask_ai

def load_kb(country):
    with open(f"data/{country}.json", "r", encoding="utf-8") as f:
        return json.load(f)

def detect_countries(question):
    q = question.lower()
    countries = []

    if "uae" in q or "united arab emirates" in q:
        countries.append("uae")

    if "netherlands" in q or "dutch" in q or "ncsc" in q:
        countries.append("netherlands")

    if "new jersey" in q or "nj" in q or "njccic" in q:
        countries.append("newjersey")

    return countries

def detect_topic(question):
    q = question.lower()

    if "law" in q or "crime" in q:
        return "laws"
    if "portal" in q or "site" in q or "sitemap" in q:
        return "portals"
    if "report" in q:
        return "reporting"
    if "feature" in q:
        return "features"
    if "scrape" in q or "latest" in q:
        return "scrape"

    return "ai"

def chatbot():
    print("Chatbot ready. Ask your questions about cyber laws in UAE, Netherlands, or New Jersey.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Chatbot: Goodbye!")
            break

        if not is_allowed(question):
            print("\n❌ Out of scope. This chatbot ONLY answers:")
            print("- Cyber laws\n- Cybercrime rules\n- Cybersecurity guidelines\n- Reporting methods\n- Portal features")
            print("Related to: UAE, Netherlands, New Jersey.\n")
            continue

        topic = detect_topic(question)
        countries = detect_countries(question)

        if not countries:
            print("\n❌ Please specify a valid country: UAE, Netherlands, or New Jersey.\n")
            continue

        for country in countries:
            kb = load_kb(country)

            print(f"\n===== {country.upper()} =====")

            # ONLY SCRAPE WHEN USER ASKS
            if topic == "scrape":
                print("Scraping latest data...")
                try:
                    if country == "uae":
                        scraped = scrape_uae()
                    elif country == "netherlands":
                        scraped = scrape_netherlands()
                    else:
                        scraped = scrape_newjersey()

                    print("\n--- Scraped Data (Headings) ---")
                    for h in scraped:
                        print("- " + h)

                except Exception as e:
                    print("❌ Scraping failed:", e)

                continue  # skip knowledge base

            # SERVE KNOWLEDGE BASE
            print(f"\n--- {topic.capitalize()} ---")
            if topic in kb and kb[topic]:
                for item in kb[topic]:
                    if "title" in item:
                        print(f"- {item['title']} → {item['link']}")
                    else:
                        print("- " + str(item))
            else:
                print("No information available.")

        print("\n")

if __name__ == "__main__":
    chatbot()
