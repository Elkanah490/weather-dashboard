# main.py

import re
from services.api import fetch_weather, parse_weather
from utils.formatter import print_full_report, print_error


def is_valid_city(city):
    """Validate city name using regex — letters and spaces only."""
    pattern = r"^[a-zA-Z\s\-]+$"
    return bool(re.match(pattern, city.strip()))


def get_city_input():
    """Ask user for a city name with validation."""
    while True:
        city = input("Enter city name (or 'quit' to exit): ").strip()

        if city.lower() == "quit":
            return None

        if not city:
            print("City name cannot be empty. Try again.")
            continue

        if not is_valid_city(city):
            print("Invalid city name. Use letters only. Try again.")
            continue

        return city


def main():
    print()
    print("=" * 40)
    print("   Welcome to Weather Dashboard")
    print("=" * 40)

    while True:
        city = get_city_input()

        if city is None:
            print("Goodbye!")
            break

        print(f"\nFetching weather for {city.title()}...")

        data = fetch_weather(city)

        if data is None:
            print_error("Could not fetch weather. Try another city.")
            continue

        weather = parse_weather(data)
        print_full_report(weather)

        another = input("Check another city? (yes/no): ").strip().lower()
        if another != "yes":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()