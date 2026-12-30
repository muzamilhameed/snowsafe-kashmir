import pandas as pd
import streamlit as st

st.title("SnowSafe Kashmir")
st.write("Check weather, avalanche risk and roads before you travel in snow.")
st.warning("Demo app. Alerts and road status are sample data. "
           "Confirm with J&K Traffic Police and district authorities before travelling. "
           "In an emergency call 112.")

df = pd.read_csv("sample_data.csv")
a, b = st.columns(2)
a.metric("High avalanche risk areas (demo)", int(((df.type == "avalanche") & (df.level == "High")).sum()))
b.metric("Closed roads (demo)", int(((df.type == "road") & (df.level == "Closed")).sum()))

st.page_link("weather.py", label="Weather forecast", icon="🌨️")
st.page_link("avalanche.py", label="Avalanche alerts", icon="🏔️")
st.page_link("roads.py", label="Road status", icon="🛣️")
st.page_link("reports.py", label="Community reports", icon="📝")
