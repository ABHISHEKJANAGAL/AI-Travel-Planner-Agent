import os
import requests
import re
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("AVIATION_STACK")

# Common airport codes
AIRPORT_CODES = {
    "delhi": "DEL",
    "mumbai": "BOM",
    "bangalore": "BLR",
    "bengaluru": "BLR",
    "hyderabad": "HYD",
    "chennai": "MAA",
    "kolkata": "CCU",
    "pune": "PNQ",
    "jaipur": "JAI",
    "goa": "GOI",
    "dubai": "DXB",
    "london": "LHR",
    "new york": "JFK"
}


def search_flight(query):

    query = query.lower()

    source = None
    destination = None

    # Identify source and destination
    match = re.search(r"from (.+?) to (.+)", query)

    if match:
        source = match.group(1).strip()
        destination = match.group(2).strip()

    if not source or not destination:
        return "Please provide route like: From Delhi to Mumbai."

    dep_iata = AIRPORT_CODES.get(source)
    arr_iata = AIRPORT_CODES.get(destination)

    if not dep_iata or not arr_iata:
        return "Airport code not available for this city."

    url = "https://api.aviationstack.com/v1/flights"

    params = {
        "access_key": API_KEY,
        "dep_iata": dep_iata,
        "arr_iata": arr_iata,
        "limit": 5
    }

    try:

        response = requests.get(url, params=params, timeout=20)
        response.raise_for_status()

        data = response.json()

        if "error" in data:
            return f"API Error: {data['error']}"

        results = []

        for flight in data.get("data", []):

            airline = flight.get("airline", {}).get("name", "Unknown")
            departure = flight.get("departure", {}).get("airport", "Unknown")
            arrival = flight.get("arrival", {}).get("airport", "Unknown")
            status = flight.get("flight_status", "Unknown")

            results.append(f"""
Airline: {airline}
Departure: {departure}
Arrival: {arrival}
Status: {status}
""")

        if not results:
            return f"No flights found from {source} to {destination}."

        return "\n".join(results)

    except requests.RequestException as e:
        return f"Flight API request failed: {str(e)}"