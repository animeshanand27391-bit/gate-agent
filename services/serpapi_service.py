import os
from serpapi.google_search import GoogleSearch
from dotenv import load_dotenv

load_dotenv()

def search_flights(origin: str, destination: str, date: str, adults: int = 1, return_date: str = None) -> list:
    """Search flights using SerpApi Google Flights engine."""

    api_key = os.getenv("SERPAPI_API_KEY")
    if not api_key:
        raise ValueError("SERPAPI_API_KEY not found in .env")

    params = {
        "engine": "google_flights",
        "departure_id": origin.upper(),
        "arrival_id": destination.upper(),
        "outbound_date": date,
        "type": "1" if return_date else "2",
        "currency": "USD",
        "hl": "en",
        "adults": adults,
        "api_key": api_key
    }

    if return_date:
        params["return_date"] = return_date

    search = GoogleSearch(params)
    results = search.get_dict()

    if "error" in results:
        raise Exception(f"SerpApi error: {results['error']}")

    flights = []
    all_offers = results.get("best_flights", []) + results.get("other_flights", [])

    for offer in all_offers:
        legs = offer.get("flights", [])
        if not legs:
            continue

        first_leg = legs[0]
        last_leg = legs[-1]
        stops = len(legs) - 1

        flights.append({
            "airline": first_leg.get("airline", "Unknown"),
            "flight_number": first_leg.get("flight_number", ""),
            "price": offer.get("price", 0),
            "stops": stops,
            "duration": offer.get("total_duration", 0),  # in minutes
            "departure_time": first_leg["departure_airport"].get("time", ""),
            "arrival_time": last_leg["arrival_airport"].get("time", ""),
            "travel_class": first_leg.get("travel_class", "Economy"),
            "booking_token": offer.get("booking_token", "")
        })

    return flights
