# scripts/flight_engine.py
import requests
from datetime import datetime, timedelta

def get_network_wide_24h_flights_payload():
    """
    Generates the FlightAware AeroAPI query configuration.
    Searches network-wide departures for Republic (RPA) and Mesa (ASH)
    starting from exactly 1 hour out from the execution moment up to 25 hours out.
    """
    now = datetime.now()
    one_hour_from_now = now + timedelta(hours=1)
    twenty_five_hours_out = one_hour_from_now + timedelta(hours=24)
    
    start_epoch = int(one_hour_from_now.timestamp())
    end_epoch = int(twenty_five_hours_out.timestamp())
    
    operators = "RPA,ASH"
    query_string = f"-operator {{{operators}}} -offtime_range {{{start_epoch} {end_epoch}}}"
    
    return {
        "query": query_string,
        "max_pages": 10
    }

def fetch_flights_from_aeroapi(api_key):
    """
    Executes the request against FlightAware's endpoint.
    """
    url = "https://aeroapi.flightaware.com/aeroapi/flights/search"
    headers = {"x-apikey": api_key}
    payload = get_network_wide_24h_flights_payload()
    
    try:
        response = requests.get(url, headers=headers, params=payload, timeout=10)
        if response.status_code == 200:
            return response.json().get('flights', [])
        else:
            print(f"Error {response.status_code}: {response.text}")
            return []
    except Exception as e:
        print(f"API Connection Failed: {str(e)}")
        return []

if __name__ == '__main__':
    payload_config = get_network_wide_24h_flights_payload()
    print("Generated Query String:", payload_config["query"])
