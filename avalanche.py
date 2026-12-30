import pandas as pd
import streamlit as st

st.title("Avalanche alerts")
st.warning("Sample data, not a real warning. Check official DGRE and district disaster management bulletins.")
df = pd.read_csv("sample_data.csv").query("type == 'avalanche'")
levels = st.multiselect("Risk level", ["High", "Medium", "Low"], default=["High", "Medium", "Low"])
box = {"High": st.error, "Medium": st.warning, "Low": st.info}
shown = df[df.level.isin(levels)]
if shown.empty:
    st.write("No entries for these levels. This does not mean an area is safe.")
for row in shown.itertuples():
    box[row.level](f"**{row.location}: {row.level} risk**. {row.detail}")

st.subheader("If you are in avalanche terrain")
st.markdown("""
- Avoid steep slopes during and just after heavy snowfall.
- Carry a transceiver, probe and shovel, and know how to use them.
- Never travel alone, and cross risky slopes one person at a time.
""")
