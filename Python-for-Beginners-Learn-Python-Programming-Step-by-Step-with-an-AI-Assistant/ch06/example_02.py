# weather_params.py — Building clean query parameters
import requests

endpoint = "https://api.open-meteo.com/v1/forecast"
query = {
    "latitude": 23.02,
    "longitude": 72.57,
    "current_weather": "true",
}

req = requests.Request("GET", endpoint, params=query).prepare()
print("Prepared URL:", req.url)
