# extract_forecast.py — Separating JSON parsing from network I/O
def extract_current_weather(api_json: dict) -> dict:
    """Pull temperature and windspeed from an Open-Meteo response."""
    current = api_json.get("current_weather", {})
    return {
        "temp_c": current.get("temperature"),
        "wind_kmh": current.get("windspeed"),
        "is_day": bool(current.get("is_day", 1)),
    }


sample_api = {"current_weather": {"temperature": 29.4, "windspeed": 11.2, "is_day": 1}}
print("Parsed weather:", extract_current_weather(sample_api))
