
import pandas as pd

df = pd.read_csv("data/conveyor_readings.csv")

# Equipment performance summary
summary = (
    df.groupby("equipment_id")
    .agg(
        average_temperature=("temperature_c", "mean"),
        maximum_temperature=("temperature_c", "max"),
        average_vibration=("vibration_mm_s", "mean"),
        average_speed=("speed_m_s", "mean"),
        average_load=("load_percent", "mean"),
        total_readings=("equipment_id", "count")
    )
    .round(2)
)

print(summary)

# Count equipment conditions
print("\nCondition distribution:")
print(df["condition"].value_counts())

# Identify critical equipment
critical = df[df["condition"] == "CRITICAL"]

print("\nCritical readings:")
print(critical)
