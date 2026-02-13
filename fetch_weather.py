import requests
import pandas as pd
from datetime import datetime

# Paris-Montsouris
latitude = 48.8217
longitude = 2.3378

url = "https://archive-api.open-meteo.com/v1/archive"
params = {
    "latitude": latitude,
    "longitude": longitude,
    "start_date": "2024-12-17",
    "end_date": "2025-02-13",
    "hourly": "temperature_2m,relative_humidity_2m,pressure_msl",
    "timezone": "Europe/Paris",
}

response = requests.get(url, params=params)
data = response.json()

df = pd.DataFrame(
    {
        "time": pd.to_datetime(data["hourly"]["time"]),
        "temp": data["hourly"]["temperature_2m"],
        "rhum": data["hourly"]["relative_humidity_2m"],
        "pres": data["hourly"]["pressure_msl"],
    }
)

df.set_index("time", inplace=True)
df.to_csv("data/outdoor.csv")

print(f"Downloaded {len(df)} hourly records")
