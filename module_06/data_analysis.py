import pandas as pd

df = pd.read_csv("data/telemetry.csv")

df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
df["temperature_c"] = pd.to_numeric(df["temperature_c"], errors="coerce")
df["vibration_mm_s"] = pd.to_numeric(df["vibration_mm_s"], errors="coerce")

df = df.dropna(subset=["timestamp", "equipment_id", "temperature_c"])
df = df.drop_duplicates()

summary = (
    df.groupby("equipment_id", as_index=False)
      .agg(
          average_temperature_c=("temperature_c", "mean"),
          maximum_temperature_c=("temperature_c", "max"),
          reading_count=("temperature_c", "count")
      )
)

print(summary)
summary.to_csv("data/equipment_temperature_summary.csv", index=False)
