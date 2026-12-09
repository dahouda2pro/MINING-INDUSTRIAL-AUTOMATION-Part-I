
# ============================================================
# simulator.py
# INDUSTRIAL CONVEYOR TELEMETRY DATA GENERATOR
# Mining Industrial Automation - Training
# ============================================================

import csv
import random
import time
import logging

from pathlib import Path
from datetime import datetime, timezone

# ============================================================
# 1. CONFIGURATION
# ============================================================

OUTPUT = Path("data/conveyor_readings.csv")

EQUIPMENT_IDS = [
    "CV001",
    "CV002",
    "CV003",
    "CV004"
]

NUMBER_OF_READINGS = 100
SAMPLING_INTERVAL = 0.1  # Seconds

# Thresholds (illustrative training values only)
TEMP_WARNING = 80
TEMP_CRITICAL = 90

VIBRATION_WARNING = 5.0
VIBRATION_CRITICAL = 7.0

# Reproducible random data: remove this line for varied runs
random.seed(42)

# ============================================================
# 2. LOGGING CONFIGURATION
# ============================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# ============================================================
# 3. CREATE OUTPUT DIRECTORY
# ============================================================

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

# ============================================================
# 4. GENERATE SENSOR READINGS
# ============================================================

def generate_reading(equipment_id):

    # Simulate equipment operating conditions
    speed = round(random.uniform(0, 4), 2)

    if speed <= 0.2:
        status = "STOPPED"
        temperature = random.uniform(55, 70)
        vibration = random.uniform(0, 1)
        motor_current = 0
        load = 0

    else:
        status = "RUNNING"

        temperature = random.uniform(60, 95)
        vibration = random.uniform(1, 8)
        motor_current = random.uniform(20, 120)
        load = random.uniform(20, 100)

    # Round measurements
    temperature = round(temperature, 1)
    vibration = round(vibration, 2)
    motor_current = round(motor_current, 2)
    load = round(load, 1)

    # Determine equipment condition
    if (
        temperature >= TEMP_CRITICAL
        or vibration >= VIBRATION_CRITICAL
    ):
        condition = "CRITICAL"

    elif (
        temperature >= TEMP_WARNING
        or vibration >= VIBRATION_WARNING
    ):
        condition = "WARNING"

    else:
        condition = "NORMAL"

    # Timestamp in UTC
    timestamp = datetime.now(timezone.utc).isoformat()

    return {
        "timestamp": timestamp,
        "equipment_id": equipment_id,
        "temperature_c": temperature,
        "speed_m_s": speed,
        "vibration_mm_s": vibration,
        "motor_current_a": motor_current,
        "load_percent": load,
        "status": status,
        "condition": condition
    }


# ============================================================
# 5. MAIN SIMULATION
# ============================================================

def run_simulator():

    fieldnames = [
        "timestamp",
        "equipment_id",
        "temperature_c",
        "speed_m_s",
        "vibration_mm_s",
        "motor_current_a",
        "load_percent",
        "status",
        "condition"
    ]

    total_readings = 0

    logging.info("Starting conveyor telemetry simulator")

    with OUTPUT.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for reading_number in range(NUMBER_OF_READINGS):

            for equipment_id in EQUIPMENT_IDS:

                reading = generate_reading(equipment_id)

                writer.writerow(reading)

                total_readings += 1

                logging.info(
                    "%s | Temp: %.1f C | Speed: %.2f m/s | "
                    "Vibration: %.2f mm/s | Status: %s | Condition: %s",
                    reading["equipment_id"],
                    reading["temperature_c"],
                    reading["speed_m_s"],
                    reading["vibration_mm_s"],
                    reading["status"],
                    reading["condition"]
                )

            # Ensure readings are written to disk
            file.flush()

            time.sleep(SAMPLING_INTERVAL)

    logging.info("Simulation completed")
    logging.info("Total readings generated: %s", total_readings)
    logging.info("Output file: %s", OUTPUT)


# ============================================================
# 6. EXECUTION
# ============================================================

if __name__ == "__main__":
    run_simulator()
