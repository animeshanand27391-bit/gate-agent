from serpapi.google_search import GoogleSearch
import os
from dotenv import load_dotenv

load_dotenv()

params = {
    "engine": "google_flights",
    "departure_id": "SEA",
    "arrival_id": "AMS",
    "outbound_date": "2026-06-30",
    "type": "2",              # 1=round trip, 2=one way
    "currency": "USD",
    "hl": "en",
    "api_key": os.getenv("SERPAPI_API_KEY")
}

search = GoogleSearch(params)
results = search.get_dict()

print("Keys in response:", list(results.keys()))
print("\nBest flights:", results.get("best_flights", "NOT FOUND"))
print("\nOther flights:", results.get("other_flights", "NOT FOUND"))
print("\nError:", results.get("error", "none"))
