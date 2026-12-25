import calendar
import streamlit as st
import pandas as pd
from filters import apply_filters
import charts as ch

st.set_page_config(page_title="DG Khan Weather Dashboard", layout="wide")


@st.cache_data
def load():
    return pd.read_csv("data/dgkhan_clean.csv", parse_dates=["date"])


df = load()
MIN_D, MAX_D = df["date"].min().date(), df["date"].max().date()
T_MIN = float(df["temperature_2m_mean"].min())
T_MAX = float(df["temperature_2m_mean"].max())

DEFAULTS = {"date_range": (MIN_D, MAX_D), "season": "All",
            "temp_range": (T_MIN, T_MAX), "months": [], "text": ""}
for k, v in DEFAULTS.items():
    st.session_state.setdefault(k, v)


def reset():
    for k, v in DEFAULTS.items():
        st.session_state[k] = v


# ---------- Sidebar filters ----------
st.sidebar.header("Filters")
st.sidebar.date_input("Date range", min_value=MIN_D, max_value=MAX_D, key="date_range")
st.sidebar.selectbox("Season", ["All"] + ch.SEASON_ORDER, key="season")
st.sidebar.slider("Mean temperature (°C)", T_MIN, T_MAX, key="temp_range")
st.sidebar.multiselect("Months (empty = all)", list(calendar.month_name)[1:], key="months")
st.sidebar.text_input("Search weather type (e.g. rain)", key="text")
st.sidebar.button("Reset filters", on_click=reset)

if len(st.session_state["date_range"]) != 2:
    st.info("Pick both a start date and an end date.")
    st.stop()

f = apply_filters(df, st.session_state["date_range"], st.session_state["season"],
                  st.session_state["temp_range"], st.session_state["months"],
                  st.session_state["text"])

# ---------- Header ----------
st.title("Dera Ghazi Khan Weather Dashboard (2015-2025)")
st.write("Explore daily temperature, rainfall, wind and humidity. "
         "Use the filters on the left, and every chart updates together.")

if f.empty:
    st.warning("No data matches these filters. Click Reset filters.")
    st.stop()

# ---------- KPI cards ----------
hot = f.loc[f["temperature_2m_max"].idxmax()]
cold = f.loc[f["temperature_2m_min"].idxmin()]
k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total records", f"{len(f):,}")
k2.metric("Avg temperature", f"{f['temperature_2m_mean'].mean():.1f} °C")
k3.metric(f"Hottest day ({hot['date'].strftime('%d %b %Y')})", f"{hot['temperature_2m_max']:.1f} °C")
k4.metric(f"Coldest night ({cold['date'].strftime('%d %b %Y')})", f"{cold['temperature_2m_min']:.1f} °C")
k5.metric("Rainy days", f"{(f['rainy_day'] == 'Rainy').sum():,}")

# ---------- Section 1 ----------
st.subheader("Temperature")
c1, c2 = st.columns(2)
c1.pyplot(ch.line_temp(f))
c2.pyplot(ch.hist_temp(f))

# ---------- Section 2 ----------
st.subheader("Rainfall and Weather Types")
c1, c2, c3 = st.columns(3)
c1.pyplot(ch.pie_rainy(f))
c2.pyplot(ch.bar_rain_month(f))
c3.pyplot(ch.area_cum_rain(f))
st.pyplot(ch.count_weather(f))

# ---------- Section 3 ----------
st.subheader("Seasons and Relationships")
c1, c2 = st.columns(2)
c1.pyplot(ch.violin_temp(f))
c2.pyplot(ch.box_wind(f))
c1, c2 = st.columns(2)
c1.pyplot(ch.scatter_temp_humidity(f))
c2.pyplot(ch.heatmap_corr(f))