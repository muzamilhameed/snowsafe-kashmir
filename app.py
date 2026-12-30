import streamlit as st

st.set_page_config(page_title="SnowSafe Kashmir", page_icon="❄️")
st.navigation([
    st.Page("home.py", title="Home", default=True),
    st.Page("weather.py", title="Weather"),
    st.Page("avalanche.py", title="Avalanche alerts"),
    st.Page("roads.py", title="Road status"),
    st.Page("reports.py", title="Community reports"),
]).run()
