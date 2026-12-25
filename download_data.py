import requests

# Open-Meteo (daily weather, CC BY 4.0)
daily = ("temperature_2m_max,temperature_2m_min,temperature_2m_mean,"
         "apparent_temperature_max,precipitation_sum,rain_sum,"
         "wind_speed_10m_max,wind_gusts_10m_max,wind_direction_10m_dominant,"
         "shortwave_radiation_sum,et0_fao_evapotranspiration,"
         "sunshine_duration,weather_code")
url1 = ("https://archive-api.open-meteo.com/v1/archive"
        "?latitude=30.05&longitude=70.64"
        "&start_date=2015-01-01&end_date=2025-12-31"
        f"&daily={daily}&timezone=Asia%2FKarachi&format=csv")
r = requests.get(url1, timeout=120)
r.raise_for_status()
open("data/open-meteo-dgkhan-2015-2025.csv", "w", encoding="utf-8").write(r.text)

# NASA POWER (humidity, pressure, etc.)
url2 = ("https://power.larc.nasa.gov/api/temporal/daily/point"
        "?parameters=T2M,RH2M,PS,WS2M,PRECTOTCORR"
        "&community=AG&longitude=70.64&latitude=30.05"
        "&start=20150101&end=20251231&format=CSV")
r = requests.get(url2, timeout=120)
r.raise_for_status()
open("data/nasa-power-dgkhan-2015-2025.csv", "w", encoding="utf-8").write(r.text)

print("Done")