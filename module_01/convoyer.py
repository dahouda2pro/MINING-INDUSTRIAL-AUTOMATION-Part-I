# module_01/conveyor_basic.py
equipment = "Conveyor CV001"
temperature_c = float(input("Motor temperature (C): "))
speed_m_s = float(input("Belt speed (m/s): "))
status = input("Status (RUNNING/STOPPED): ")

print("\n--- EQUIPMENT REPORT ---")
print("Equipment:", equipment)
print("Temperature:", temperature_c, "C")
print("Speed:", speed_m_s, "m/s")
print("Status:", status)
