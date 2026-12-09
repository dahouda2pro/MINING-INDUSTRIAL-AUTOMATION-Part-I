""""
Read a small CSV file of equipment measurements, validate each temperature, and write warning records to a second CSV file. Log invalid rows.
"""

import csv
import logging
from pathlib import Path

logging.basicConfig(
    filename="equipment_monitor.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

source = Path("data/equipment_readings.csv")
alerts = Path("data/temperature_alerts.csv")
alerts.parent.mkdir(exist_ok=True)

with source.open(newline="", encoding="utf-8") as file:
    rows = csv.DictReader(file)
    with alerts.open("w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=["equipment_id", "temperature_c"])
        writer.writeheader()
        for row in rows:
            try:
                temp = float(row["temperature_c"])
                if temp >= 90:
                    writer.writerow({
                        "equipment_id": row["equipment_id"],
                        "temperature_c": temp
                    })
                    logging.warning("High temperature for %s", row["equipment_id"])
            except (ValueError, KeyError) as error:
                logging.error("Invalid row %s: %s", row, error)
