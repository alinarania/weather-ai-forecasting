import os
import requests
import json

from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

TOKEN = os.getenv("AQICN_API_TOKEN")
CITY = os.getenv("CITY", "Karachi")

URL = f"https://api.waqi.info/feed/{CITY}/"

params = {
    "token": TOKEN
}

try:
    response = requests.get(
        URL,
        params=params,
        timeout=20
    )

    response.raise_for_status()

    result = response.json()

    if result.get("status") != "ok":
        raise ValueError(f"AQICN API error: {result}")

    air_data = result["data"]

    print("Air quality data retrieved successfully!")

    print("AQI:", air_data.get("aqi"))

    print("City:", air_data.get("city", {}).get("name"))

    print("Available measurements:")

    for pollutant, details in air_data.get("iaqi", {}).items():
        print(pollutant, ":", details.get("v"))

    output_folder = Path("data/raw")
    output_folder.mkdir(parents=True, exist_ok=True)

    with open(output_folder / "air_quality_data.json", "w") as file:
        json.dump(air_data, file, indent=4)

    print("Raw air quality data saved!")

except (requests.exceptions.RequestException, ValueError) as error:
    print("AQICN request failed:", error)