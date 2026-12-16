# weather_parser.py
def parse_weather_summary(payload: dict) -> str:
    """Format temperature and windspeed from an Open-Meteo payload."""
    current = payload.get("current_weather", {})
    temp = current.get("temperature", "N/A")
    wind = current.get("windspeed", "N/A")
    return f"{temp} C | Wind {wind} km/h"


mock_weather = {"current_weather": {"temperature": 28.5, "windspeed": 12.0}}
print(parse_weather_summary(mock_weather))
