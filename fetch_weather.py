from meteostat import Point, Hourly
from datetime import datetime

location = Point(48.8217, 2.3378)

data = Hourly(location, start=datetime(2024, 12, 17), end=datetime(2025, 2, 13))
data = data.fetch()
data.to_csv("outdoor_montsouris.csv")
