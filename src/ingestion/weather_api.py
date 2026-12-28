import os
import requests
import json

from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
CITY = os.getenv("CITY", "Karachi")

# OpenWeather current weather endpoint
URL = "https://api.openweathermap.org/data/2.5/weather"

params = {
    "q": CITY,
    "appid": API_KEY,
    "units": "metric"
}

try:
    response = requests.get(URL, params=params, timeout=20)

    response.raise_for_status()

    weather_data = response.json()

    print("Weather data retrieved successfully!")

    print("City:", weather_data["name"])
    print("Temperature:", weather_data["main"]["temp"])
    print("Humidity:", weather_data["main"]["humidity"])
    print("Wind speed:", weather_data["wind"]["speed"])
    print("Wind direction:", weather_data["wind"].get("deg"))

    # Save raw response
    output_folder = Path("data/raw")
    output_folder.mkdir(parents=True, exist_ok=True)

    with open(output_folder / "weather_data.json", "w") as file:
        json.dump(weather_data, file, indent=4)

    print("Raw weather data saved!")

except requests.exceptions.RequestException as error:
    print("API request failed:", error)