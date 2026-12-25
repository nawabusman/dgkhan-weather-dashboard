import matplotlib.pyplot as plt
import seaborn as sns

MAIN = "#1f77b4"
SEASON_COLORS = {"Winter": "#4c78a8", "Spring": "#54a24b", "Summer": "#e45756",
                 "Monsoon": "#72b7b2", "Autumn": "#f58518"}
SEASON_ORDER = ["Winter", "Spring", "Summer", "Monsoon", "Autumn"]
MONTH_ORDER = ["January", "February", "March", "April", "May", "June", "July",
               "August", "September", "October", "November", "December"]
sns.set_theme(style="whitegrid")


def _new(w=6, h=3.6):
    fig, ax = plt.subplots(figsize=(w, h))
    return fig, ax


def _done(fig, ax, title, xlabel="", ylabel=""):
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    fig.tight_layout()
    plt.close(fig)
    return fig


def pie_rainy(df):
    fig, ax = _new()
    counts = df["rainy_day"].value_counts()
    ax.pie(counts, labels=counts.index, autopct="%1.1f%%",
           colors=[MAIN, "#f58518"][:len(counts)], startangle=90)
    return _done(fig, ax, "Rainy vs Dry Days")


def hist_temp(df):
    fig, ax = _new()
    sns.histplot(df["temperature_2m_mean"], bins=30, kde=True, color=MAIN, ax=ax)
    return _done(fig, ax, "Distribution of Daily Mean Temperature",
                 "Temperature (°C)", "Number of days")


def line_temp(df):
    fig, ax = _new()
    s = df.set_index("date")["temperature_2m_mean"]
    ax.plot(s.index, s.values, color=MAIN, alpha=0.3, label="Daily")
    ax.plot(s.index, s.rolling(30, min_periods=1).mean(), color="#e45756",
            label="30-day average")
    ax.legend()
    return _done(fig, ax, "Temperature Trend Over Time", "Date", "Temperature (°C)")


def bar_rain_month(df):
    fig, ax = _new()
    avg = df.groupby("month_name")["precipitation_sum"].mean()
    avg = avg.reindex([m for m in MONTH_ORDER if m in avg.index])
    ax.bar(avg.index, avg.values, color=MAIN)
    ax.tick_params(axis="x", rotation=60)
    return _done(fig, ax, "Average Daily Rainfall by Month", "Month", "Rain (mm/day)")


def scatter_temp_humidity(df):
    fig, ax = _new()
    sns.scatterplot(data=df, x="humidity_pct", y="temperature_2m_mean", hue="season",
                    hue_order=SEASON_ORDER, palette=SEASON_COLORS, s=18, ax=ax)
    return _done(fig, ax, "Temperature vs Humidity", "Humidity (%)", "Temperature (°C)")


def box_wind(df):
    fig, ax = _new()
    sns.boxplot(data=df, x="season", y="wind_speed_10m_max", order=SEASON_ORDER,
                palette=SEASON_COLORS, hue="season", legend=False, ax=ax)
    return _done(fig, ax, "Max Wind Speed by Season", "Season", "Wind speed (km/h)")


def heatmap_corr(df):
    fig, ax = _new(6, 4.5)
    cols = ["temperature_2m_mean", "precipitation_sum", "wind_speed_10m_max",
            "humidity_pct", "pressure_kpa", "sunshine_hours",
            "shortwave_radiation_sum", "et0_fao_evapotranspiration"]
    sns.heatmap(df[cols].corr(), annot=True, fmt=".2f", cmap="coolwarm",
                center=0, annot_kws={"size": 7}, ax=ax)
    return _done(fig, ax, "Correlation Heatmap")


def area_cum_rain(df):
    fig, ax = _new()
    monthly = df.set_index("date")["precipitation_sum"].resample("ME").sum().cumsum()
    ax.fill_between(monthly.index, monthly.values, color=MAIN, alpha=0.5)
    ax.plot(monthly.index, monthly.values, color=MAIN)
    return _done(fig, ax, "Cumulative Rainfall Over Time", "Date", "Total rain (mm)")


def count_weather(df):
    fig, ax = _new()
    order = df["weather_desc"].value_counts().index
    sns.countplot(data=df, y="weather_desc", order=order, color=MAIN, ax=ax)
    return _done(fig, ax, "Days per Weather Type", "Number of days", "Weather")


def violin_temp(df):
    fig, ax = _new()
    sns.violinplot(data=df, x="season", y="temperature_2m_mean", order=SEASON_ORDER,
                   palette=SEASON_COLORS, hue="season", legend=False, ax=ax)
    return _done(fig, ax, "Temperature Density by Season", "Season", "Temperature (°C)")