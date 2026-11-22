"""Fetch current weather from the free Open-Meteo API (no API key needed) and print it."""

import json
import urllib.parse
import urllib.request

# Location: Bengaluru. Change these to any latitude/longitude.
CITY = "Bengaluru"
LATITUDE = 12.97
LONGITUDE = 77.59

API_URL = "https://api.open-meteo.com/v1/forecast"


def fetch_current_weather(latitude, longitude):
    params = urllib.parse.urlencode({
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    })
    with urllib.request.urlopen(f"{API_URL}?{params}", timeout=10) as response:
        return json.load(response)


def main():
    data = fetch_current_weather(LATITUDE, LONGITUDE)
    current = data["current"]
    units = data["current_units"]

    print(f"Location : {CITY} ({data['latitude']}, {data['longitude']})")
    print(f"Time     : {current['time']} ({data['timezone']})")
    print(f"Temp     : {current['temperature_2m']} {units['temperature_2m']}")
    print(f"Humidity : {current['relative_humidity_2m']} {units['relative_humidity_2m']}")
    print(f"Wind     : {current['wind_speed_10m']} {units['wind_speed_10m']}")


if __name__ == "__main__":
    main()
