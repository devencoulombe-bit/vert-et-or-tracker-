import json
from datetime import datetime, timezone
import requests
from bs4 import BeautifulSoup

# Replace this with your exact RSEQ team schedule URL later if needed
RSEQ_URL = "https://www.rseq.ca"

def fetch_scores():
    games = []
    try:
        response = requests.get(RSEQ_URL, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        # Scraper parsing logic goes here once we plug in the exact RSEQ schedule URL
    except Exception as e:
        print(f"Fetch warning: {e}")

    data = {
        "team": "SSJ Vert et Or",
        "last_updated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "games": games
    }

    with open("games.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print("Successfully updated games.json")

if __name__ == "__main__":
    fetch_scores()
