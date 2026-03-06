import pandas as pd
from geopy.geocoders import Nominatim
from time import sleep

# load unique cities from PM2.5 data
pm25 = pd.read_csv("processed/pm25_2015_jan_apr_clean.csv")
cities = pm25['city'].unique()

geolocator = Nominatim(user_agent="aqi_project")

records = []

for city in cities:
    try:
        location = geolocator.geocode(f"{city}, India")
        if location:
            records.append({
                "city": city,
                "latitude": location.latitude,
                "longitude": location.longitude
            })
            print(f"✔ {city}")
        else:
            print(f"❌ Not found: {city}")
    except:
        print(f"⚠ Error: {city}")

    sleep(1)  # respect API limits

df = pd.DataFrame(records)
df.to_csv("processed/city_latlon.csv", index=False)

print("\nSaved city_latlon.csv with", len(df), "cities")