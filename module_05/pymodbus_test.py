
import logging
from pymodbus.client import ModbusTcpClient

# ==========================================
# 1. CONFIGURATION
# ==========================================

PLC_HOST = "127.0.0.1"
PLC_PORT = 502
DEVICE_ID = 1

REGISTER_ADDRESS = 0
REGISTER_COUNT = 1

# ==========================================
# 2. LOGGING
# ==========================================

logging.basicConfig(
    filename="plc_monitor.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

# ==========================================
# 3. MODBUS CLIENT
# ==========================================

client = ModbusTcpClient(
    host=PLC_HOST,
    port=PLC_PORT,
    timeout=3
)

try:

    # Connect to PLC simulator
    if not client.connect():
        raise ConnectionError(
            "Could not connect to PLC simulator"
        )

    print("Connected to PLC successfully!")

    # ======================================
    # 4. READ HOLDING REGISTER
    # ======================================

    response = client.read_holding_registers(
        address=REGISTER_ADDRESS,
        count=REGISTER_COUNT,
        device_id=DEVICE_ID
    )

    if response.isError():

        logging.error("Modbus read failed: %s", response)

        print("Modbus read failed:", response)

    else:

        raw_value = response.registers[0]

        temperature_c = raw_value / 10.0

        print(f"Raw register value: {raw_value}")
        print(f"Temperature: {temperature_c:.1f} °C")

        logging.info(
            "Temperature received: %.1f C",
            temperature_c
        )

except Exception as error:

    logging.exception("PLC communication error")

    print("Error:", error)

finally:

    client.close()

    print("PLC connection closed.")
