# Dera Ghazi Khan Weather Dashboard (2015-2025)

An interactive dashboard built with Python and Streamlit to explore 11 years of daily weather in Dera Ghazi Khan, Punjab, Pakistan.

**Author:** Muhammad Usman
**Course:** Exploratory Data Analysis | **Instructor:** Ali Hassan Sherazi

**Live dashboard:** (paste your AWS link here after deployment)

## Dataset

| Source | What it gives | Link | License |
|---|---|---|---|
| Open-Meteo Historical Weather API | Temperature, rain, wind, sunshine, radiation, weather code | https://open-meteo.com/en/docs/historical-weather-api | CC BY 4.0 |
| NASA POWER | Humidity, pressure, wind, rainfall | https://power.larc.nasa.gov | Free and open NASA data |

- Location: latitude 30.05, longitude 70.64
- Period: 1 Jan 2015 to 31 Dec 2025 (4,018 days)
- Original files are in `data/` with their downloaded names. The cleaned file is `data/dgkhan_clean.csv` (4,018 rows, 26 columns).

## Data cleaning (Pandas)

Both sources were already fairly clean (no duplicates, no missing values), so the cleaning work was:
1. Renamed Open-Meteo columns by removing units and symbols.
2. NASA stores dates as `YEAR` and `DOY` (day of year), so a proper `date` column was rebuilt.
3. Replaced NASA's missing-value code (-999) with NaN (none were found).
4. Merged both files on `date` (4,018 matching rows).
5. Checked duplicates and missing values (none found).
6. Created new columns: `year`, `month_name`, `season`, `sunshine_hours` (seconds converted to hours), `rainy_day` (rain of 1 mm or more), and `weather_desc` (readable weather code).

## Features

- **10 charts:** pie, histogram, line, bar, scatter, box, heatmap, area, count plot, violin
- **KPI cards:** total records, average temperature, hottest day, coldest night, rainy days
- **6 filters:** date range, season dropdown, temperature slider, month multi-select, text search, reset button
- All filters update every chart and KPI card at the same time.

## How to run

1. Install Python 3.x.
2. Install the libraries:
```
pip install -r requirements.txt
```
3. Run the dashboard:
```
streamlit run app.py
```
(On Windows, if that fails, use `py -m streamlit run app.py`.)

## Project structure

```
data/            original CSV files + dgkhan_clean.csv
notebooks/       analysis.ipynb (EDA)
app.py           dashboard
charts.py        chart functions
filters.py       filter functions
clean_data.py    cleaning and merging script
download_data.py downloads the data
requirements.txt libraries
```

## Main insights

1. **Seasons differ a lot:** average temperature is about 34.1 °C in summer and 14.8 °C in winter. Monsoon (32.3 °C) is almost as hot as summer.
2. **Extremes:** the hottest day was 49.6 °C on 26 May 2024, and the coldest night was 3.0 °C on 25 Jan 2023.
3. **Warmest and coolest years:** 2016 was the warmest year (26.48 °C average) and 2020 was the coolest (24.81 °C).
4. **Rain is rare and seasonal:** only 422 of 4,018 days (about 10.5%) were rainy, and July is the rainiest month (1,044.5 mm in total across 11 years).
5. **Temperature and humidity:** the correlation is almost zero (-0.03). Hot months include both dry pre-monsoon days and humid monsoon days, so the two cancel out in a single number. The scatter plot coloured by season shows this better.

## Credits

Weather data: Open-Meteo.com (CC BY 4.0) and NASA POWER.