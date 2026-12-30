from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import streamlit as st

FILE = Path("community_reports.csv")

st.title("Community reports")
st.caption("Reports are unverified and visible to everyone using this app. Don't include phone numbers.")
with st.form("report", clear_on_submit=True):
    location = st.text_input("Location", max_chars=60)
    kind = st.selectbox("Type", ["Road blocked", "Avalanche", "Heavy snow", "Power cut", "Other"])
    detail = st.text_area("What did you see?", max_chars=300)
    if st.form_submit_button("Post report"):
        if location.strip() and detail.strip():
            when = datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%d %b %Y %H:%M")
            row = pd.DataFrame([[when, location.strip(), kind, detail.strip()]],
                               columns=["Time", "Location", "Type", "Details"])
            row.to_csv(FILE, mode="a", header=not FILE.exists(), index=False)
            st.success("Report posted.")
        else:
            st.error("Add both a location and details.")

if FILE.exists():
    st.dataframe(pd.read_csv(FILE).iloc[::-1], hide_index=True, use_container_width=True)
else:
    st.write("No reports yet. Post the first one above.")
