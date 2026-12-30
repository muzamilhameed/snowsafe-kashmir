import pandas as pd
import requests
import streamlit as st

PLACES = {"Srinagar": (34.08, 74.80), "Gulmarg": (34.05, 74.38), "Pahalgam": (34.01, 75.32),
          "Sonamarg": (34.30, 75.29), "Gurez": (34.63, 74.84)}


@st.cache_data(ttl=900)
def forecast(lat, lon):
    r = requests.get("https://api.open-meteo.com/v1/forecast", timeout=10, params={
        "latitude": lat, "longitude": lon, "timezone": "Asia/Kolkata",
        "current": "temperature_2m,wind_speed_10m,snowfall",
        "daily": "temperature_2m_max,temperature_2m_min,snowfall_sum"})
    r.raise_for_status()
    return r.json()


st.title("Weather")
place = st.selectbox("Location", PLACES)
try:
    data = forecast(*PLACES[place])
except requests.RequestException:
    st.error("Couldn't load the forecast. Check your internet connection and reload.")
    st.stop()

now = data["current"]
a, b, c = st.columns(3)
a.metric("Temperature", f"{now['temperature_2m']} °C")
b.metric("Wind", f"{now['wind_speed_10m']} km/h")
c.metric("Snowfall now", f"{now['snowfall']} cm")

days = pd.DataFrame(data["daily"]).set_index("time")
days.columns = ["High °C", "Low °C", "Snow cm"]
st.subheader("Next 7 days")
st.dataframe(days, use_container_width=True)
st.bar_chart(days["Snow cm"])
st.caption("Forecast from Open-Meteo. Mountain conditions can differ sharply from the forecast.")
