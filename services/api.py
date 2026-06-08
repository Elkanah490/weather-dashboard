import requests
import os
from dotenv import load_dotenv
load_dotenv()

API_KEY=os.getenv("API_KEY")
BASE_URL= "https://api.openweathermap.org/data/2.5/weather"

def fetch_weather(city):
    """Fetch weather data for a city and return raw JSON."""
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"    # celsius
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.HTTPError:
        if response.status_code == 404:
            print(f"City '{city}' not found. Check spelling.")
        elif response.status_code == 401:
            print("Invalid API key. Check your .env file.")
        else:
            print(f"HTTP error: {response.status_code}")
        return None

    except requests.exceptions.ConnectionError:
        print("No internet connection.")
        return None

    except requests.exceptions.Timeout:
        print("Request timed out. Try again.")
        return None


def parse_weather(data):
    """Convert raw API JSON into a Weather object."""
    from models.weather import Weather

    return Weather(
        city=data["name"],
        temperature=round(data["main"]["temp"], 1),
        feels_like=round(data["main"]["feels_like"], 1),
        humidity=data["main"]["humidity"],
        description=data["weather"][0]["description"],
        wind_speed=data["wind"]["speed"]
    )

