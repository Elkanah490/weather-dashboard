# utils/formatter.py

def print_header(city):
    """Print a formatted header."""
    print()
    print("=" * 40)
    print(f"  Weather Dashboard — {city.title()}")
    print("=" * 40)


def print_weather(weather):
    """Print weather object in a clean format."""
    print_header(weather.city)
    print(weather)
    print("=" * 40)
    print()


def print_error(message):
    """Print an error message formatted clearly."""
    print()
    print("!" * 40)
    print(f"  ERROR: {message}")
    print("!" * 40)
    print()


def get_weather_emoji(weather):
    """Return an emoji based on weather description."""
    description = weather.description.lower()

    if "rain" in description:
        return "🌧️"
    elif "cloud" in description:
        return "☁️"
    elif "clear" in description:
        return "☀️"
    elif "snow" in description:
        return "❄️"
    elif "thunder" in description:
        return "⛈️"
    elif "mist" in description or "fog" in description:
        return "🌫️"
    else:
        return "🌤️"


def print_full_report(weather):
    """Print a complete weather report with emoji."""
    emoji = get_weather_emoji(weather)
    print()
    print("=" * 40)
    print(f"  {emoji}  Weather — {weather.city.title()}")
    print("=" * 40)
    print(f"  Temperature : {weather.temperature}°C")
    print(f"  Feels like  : {weather.feels_like}°C")
    print(f"  Humidity    : {weather.humidity}%")
    print(f"  Conditions  : {weather.description.title()}")
    print(f"  Wind speed  : {weather.wind_speed} m/s")
    print(f"  Comfort     : {weather.comfort}")
    print("=" * 40)
    print()