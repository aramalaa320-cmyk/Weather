import os
import requests
from dotenv import load_dotenv

load_dotenv()

DEMO_RESPONSE = {
    "name": "Cairo",    "sys": {"country": "EG"},
    "main": {"temp": 28.4, "feels_like": 27.9, "humidity": 32, "pressure": 1013},
    "weather": [{"main": "Clear", "description": "clear sky"}],
    "wind": {"speed": 3.6},
}


class WeatherReport:
    """Stores the important fields from the API response."""

    def __init__(self, data):
        self.city = data["name"]
        self.country = data["sys"]["country"]
        self.temperature = data["main"]["temp"]
        self.feels_like = data["main"]["feels_like"]
        self.humidity = data["main"]["humidity"]
        self.pressure = data["main"]["pressure"]
        self.description = data["weather"][0]["description"]
        self.wind_speed = data["wind"]["speed"]

    def summary(self):
        line = "=" * 44
        return (
            f"\n{line}\n"
            f"   WEATHER REPORT - {self.city}, {self.country}\n"
            f"{line}\n"
            f"  Condition     : {self.description.title()}\n"
            f"  Temperature   : {self.temperature} C\n"
            f"  Feels Like    : {self.feels_like} C\n"
            f"  Humidity      : {self.humidity} %\n"
            f"  Pressure      : {self.pressure} hPa\n"
            f"  Wind Speed    : {self.wind_speed} m/s\n"
            f"{line}\n"
        )


class WeatherClient:
    """Connects to the weather API and returns parsed JSON."""

    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"

    def get_weather(self, city):
        params = {"q": city, "appid": self.api_key, "units": "metric"}
        response = requests.get(self.base_url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()


def main():
    api_key = os.getenv("WEATHER_API_KEY", "").strip()
    city = input("Enter a city name: ").strip() or "Cairo"

    if not api_key:
        print("\n[DEMO MODE] No API key found - using sample data.")
        print(WeatherReport(DEMO_RESPONSE).summary())
        return

    try:
        client = WeatherClient(api_key)
        data = client.get_weather(city)
        print("\n[LIVE DATA]")
        print(WeatherReport(data).summary())
    except requests.exceptions.Timeout:
        print("The request timed out. Please try again.")
    except requests.exceptions.ConnectionError:
        print("Cannot reach the server. Check your internet connection.")
    except requests.exceptions.HTTPError as error:
        code = error.response.status_code
        if code == 401:
            print("Invalid API key (401).")
        elif code == 404:
            print(f"City '{city}' not found (404).")
        else:
            print(f"HTTP error: {code}")
    except (KeyError, ValueError, IndexError, TypeError):
        print("Unexpected response format from the API.")


if __name__ == "__main__":
    main()