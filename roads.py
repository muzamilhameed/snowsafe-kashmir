import pandas as pd
import streamlit as st

st.title("Road status")
st.warning("Sample data. Confirm with J&K Traffic Police before you leave.")
df = pd.read_csv("sample_data.csv").query("type == 'road'")
search = st.text_input("Search a road")
df = df[df.location.str.contains(search, case=False, regex=False)]
if df.empty:
    st.write("No road matches. Try a shorter name, such as Leh or Gurez.")
else:
    table = df[["location", "level", "detail", "updated"]]
    table.columns = ["Road", "Status", "Details", "Updated"]
    st.dataframe(table, hide_index=True, use_container_width=True)
