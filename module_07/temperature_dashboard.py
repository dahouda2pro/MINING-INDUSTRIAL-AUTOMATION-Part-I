# dashboard.py
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Mining Equipment Monitor", layout="wide")
st.title("Mining Equipment Monitoring")

df = pd.read_csv("data/telemetry.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
df["temperature_c"] = pd.to_numeric(df["temperature_c"], errors="coerce")
df = df.dropna(subset=["timestamp", "temperature_c"])

equipment_ids = sorted(df["equipment_id"].dropna().unique())
selected = st.selectbox("Equipment", equipment_ids)
asset = df[df["equipment_id"] == selected].sort_values("timestamp")

if asset.empty:
    st.warning("No readings available for this equipment.")
else:
    latest = asset.iloc[-1]
    st.metric("Latest temperature", f"{latest['temperature_c']:.1f} °C")
    st.line_chart(asset.set_index("timestamp")["temperature_c"])
    st.dataframe(asset.tail(20), use_container_width=True)
