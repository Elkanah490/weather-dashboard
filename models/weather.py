class Weather:
    def __init__(self, city, temperature, feels_like, humidity, description, wind_speed):
        self.city = city
        self.temperature = temperature
        self.feels_like = feels_like
        self.humidity = humidity
        self.description = description
        self.wind_speed = wind_speed

    @property
    def is_hot(self):
        return self.temperature > 30

    @property
    def is_cold(self):
        return self.temperature < 15

    @property
    def comfort(self):
        if self.is_hot:
            return "Hot"
        elif self.is_cold:
            return "Cold"
        else:
            return "Comfortable"

    def __str__(self):
        return (
            f"City        : {self.city}\n"
            f"Temperature : {self.temperature}°C (feels like {self.feels_like}°C)\n"
            f"Humidity    : {self.humidity}%\n"
            f"Description : {self.description.title()}\n"
            f"Wind Speed  : {self.wind_speed} m/s\n"
            f"Comfort     : {self.comfort}"
        )

    def __repr__(self):
        return f"Weather(city='{self.city}', temp={self.temperature}, humidity={self.humidity})"    