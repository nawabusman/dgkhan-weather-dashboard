import re
import pandas as pd

# ---- Load ----
om = pd.read_csv("data/open-meteo-dgkhan-2015-2025.csv", skiprows=3)
with open("data/nasa-power-dgkhan-2015-2025.csv") as f:
    skip = next(i for i, line in enumerate(f) if "-END HEADER-" in line) + 1
nasa = pd.read_csv("data/nasa-power-dgkhan-2015-2025.csv", skiprows=skip)

# ---- Fix column names (remove units like "(°C)") ----
om.columns = [re.sub(r"\s*\(.*?\)", "", c).strip() for c in om.columns]
nasa = nasa.rename(columns={
    "T2M": "nasa_temp_mean", "RH2M": "humidity_pct", "PS": "pressure_kpa",
    "WS2M": "nasa_wind_speed", "PRECTOTCORR": "nasa_precip_mm"})

# ---- Build proper dates ----
om["date"] = pd.to_datetime(om["time"])
nasa["date"] = (pd.to_datetime(nasa["YEAR"].astype(str), format="%Y")
                + pd.to_timedelta(nasa["DOY"] - 1, unit="D"))
om = om.drop(columns="time")
nasa = nasa.drop(columns=["YEAR", "DOY"])

# ---- Replace NASA missing code, then merge ----
nasa = nasa.replace(-999, pd.NA)
df = om.merge(nasa, on="date", how="inner")

# ---- Quality checks ----
print("Duplicate dates:", df["date"].duplicated().sum())
df = df.drop_duplicates(subset="date").sort_values("date")
print("Missing values per column:")
print(df.isna().sum()[df.isna().sum() > 0])
num_cols = df.select_dtypes("number").columns
df[num_cols] = df[num_cols].interpolate()  # fill any gaps

# ---- New columns ----
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["month_name"] = df["date"].dt.month_name()

def season(m):
    if m in (12, 1, 2): return "Winter"
    if m in (3, 4): return "Spring"
    if m in (5, 6): return "Summer"
    if m in (7, 8, 9): return "Monsoon"
    return "Autumn"
df["season"] = df["month"].apply(season)

df["sunshine_hours"] = df["sunshine_duration"] / 3600
df["rainy_day"] = (df["precipitation_sum"] >= 1).map({True: "Rainy", False: "Dry"})

wmo = {0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
       45: "Fog", 48: "Rime fog", 51: "Light drizzle", 53: "Drizzle",
       55: "Dense drizzle", 61: "Slight rain", 63: "Moderate rain",
       65: "Heavy rain", 80: "Rain showers", 81: "Moderate showers",
       82: "Violent showers", 95: "Thunderstorm"}
df["weather_desc"] = df["weather_code"].map(wmo).fillna("Other")

# ---- Save ----
df.to_csv("data/dgkhan_clean.csv", index=False)
print("Final shape:", df.shape)
print(df.columns.tolist())
print(df.describe().T[["min", "max"]])