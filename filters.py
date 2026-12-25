import pandas as pd


def apply_filters(df, date_range, season, temp_range, months, text):
    """Apply all 5 filters. Every chart receives this filtered result."""
    out = df[(df["date"] >= pd.Timestamp(date_range[0])) &
             (df["date"] <= pd.Timestamp(date_range[1]))]
    out = out[out["temperature_2m_mean"].between(temp_range[0], temp_range[1])]
    if season != "All":
        out = out[out["season"] == season]
    if months:
        out = out[out["month_name"].isin(months)]
    if text.strip():
        out = out[out["weather_desc"].str.contains(text.strip(), case=False, na=False)]
    return out