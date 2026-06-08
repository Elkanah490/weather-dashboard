# tests/test_weather.py

import pytest
from models.weather import Weather


def make_weather(temp=25, humidity=60, description="clear sky", wind=3.5):
    """Helper to create a Weather object for testing."""
    return Weather(
        city="Nairobi",
        temperature=temp,
        feels_like=temp - 1,
        humidity=humidity,
        description=description,
        wind_speed=wind
    )


def test_weather_creation():
    weather = make_weather()
    assert weather.city == "Nairobi"
    assert weather.temperature == 25
    assert weather.humidity == 60


def test_is_hot():
    hot = make_weather(temp=35)
    cold = make_weather(temp=10)
    assert hot.is_hot == True
    assert cold.is_hot == False


def test_is_cold():
    cold = make_weather(temp=10)
    warm = make_weather(temp=25)
    assert cold.is_cold == True
    assert warm.is_cold == False


def test_comfort_hot():
    weather = make_weather(temp=35)
    assert weather.comfort == "Hot"


def test_comfort_cold():
    weather = make_weather(temp=10)
    assert weather.comfort == "Cold"


def test_comfort_comfortable():
    weather = make_weather(temp=22)
    assert weather.comfort == "Comfortable"


def test_str_output():
    weather = make_weather()
    output = str(weather)
    assert "Nairobi" in output
    assert "25" in output
    assert "60" in output


def test_repr_output():
    weather = make_weather()
    assert repr(weather) == "Weather(city='Nairobi', temp=25, humidity=60)"


def test_boundary_hot():
    exactly_hot = make_weather(temp=31)
    not_hot = make_weather(temp=30)
    assert exactly_hot.is_hot == True
    assert not_hot.is_hot == False


def test_boundary_cold():
    exactly_cold = make_weather(temp=14)
    not_cold = make_weather(temp=15)
    assert exactly_cold.is_cold == True
    assert not_cold.is_cold == False