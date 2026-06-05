import json
from langchain_core.tools import Tool
from services.serpapi_service import search_flights as _search_flights


def _search_flights_tool(query: str) -> str:
    """
    Expects a JSON string with keys: origin, destination, date, and optionally adults, return_date.
    Example: {"origin": "JFK", "destination": "LHR", "date": "2026-08-01"}
    Round trip: {"origin": "JFK", "destination": "LHR", "date": "2026-08-01", "return_date": "2026-08-15"}
    """
    try:
        params = json.loads(query)
    except json.JSONDecodeError:
        return "Error: input must be a JSON string with origin, destination, and date keys."

    origin = params.get("origin")
    destination = params.get("destination")
    date = params.get("date")
    adults = params.get("adults", 1)
    return_date = params.get("return_date")

    if not all([origin, destination, date]):
        return "Error: origin, destination, and date are required."

    try:
        flights = _search_flights(origin, destination, date, adults, return_date)
    except Exception as e:
        return f"Error searching flights: {e}"

    if not flights:
        return "No flights found for the given route and date."

    return json.dumps(flights)


def _compare_and_rank_tool(flights_json: str) -> str:
    """
    Expects a JSON string containing a list of flight dicts.
    Scores and ranks flights, returning the top 3.
    """
    try:
        flights = json.loads(flights_json)
    except json.JSONDecodeError:
        return "Error: input must be a JSON list of flight dicts."

    if not flights:
        return "No flights to rank."

    prices = [f.get("price", 0) for f in flights]
    durations = [f.get("duration", 0) for f in flights]
    stops = [f.get("stops", 0) for f in flights]

    min_price, max_price = min(prices), max(prices)
    min_dur, max_dur = min(durations), max(durations)
    min_stops, max_stops = min(stops), max(stops)

    def normalize_low(value, lo, hi):
        if hi == lo:
            return 1.0
        return 1.0 - (value - lo) / (hi - lo)

    scored = []
    for flight in flights:
        price_score = normalize_low(flight.get("price", 0), min_price, max_price) * 0.5
        stops_score = normalize_low(flight.get("stops", 0), min_stops, max_stops) * 0.3
        duration_score = normalize_low(flight.get("duration", 0), min_dur, max_dur) * 0.2
        total = price_score + stops_score + duration_score
        scored.append({**flight, "score": round(total, 4)})

    top3 = sorted(scored, key=lambda x: x["score"], reverse=True)[:3]
    return json.dumps(top3)


search_flights_tool = Tool(
    name="search_flights",
    func=_search_flights_tool,
    description=(
        "Search for available flights. "
        "Input must be a JSON string with keys: origin (IATA code), destination (IATA code), "
        "date (YYYY-MM-DD format), and optionally adults (integer) and return_date (YYYY-MM-DD, for round trips). "
        'One way example: {"origin": "JFK", "destination": "LHR", "date": "2026-08-01"} '
        'Round trip example: {"origin": "JFK", "destination": "LHR", "date": "2026-08-01", "return_date": "2026-08-15"}'
    ),
)

compare_and_rank_tool = Tool(
    name="compare_and_rank",
    func=_compare_and_rank_tool,
    description=(
        "Compare and rank a list of flights by price (50%), stops (30%), and duration (20%). "
        "Input must be a JSON list of flight dicts as returned by search_flights. "
        "Returns the top 3 ranked flights."
    ),
)

tools = [search_flights_tool, compare_and_rank_tool]
