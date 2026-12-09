# MINING-INDUSTRIAL-AUTOMATION-Part-I
Beginner to Applied Industrial Automation

## Recommended development environment
Use Ubuntu Server 24.04 for development, with access from your Windows computer through SSH or VS Code Remote SSH. 
A local computer can also be used for the first lessons.

`sudo apt update`
`sudo apt install -y python3 python3-pip python3-venv git`
`python3 -m venv .venv_lab`
`source .venv_lab/bin/activate`
`python --version`


![alt text](image.png)

## Module 01
- Exercises
1. Create variables for Pump P001: temperature 65.5, pressure 12.8 and status RUNNING. Print them with units.
2. A conveyor transports 180 tonnes/hour for 12 hours. Calculate total tonnes.
3. Planned time is 24 hours and downtime is 3 hours. Calculate operating time and availability.
4. Ask the operator to enter a motor temperature and print it in degrees Celsius.

## Module 02
- Exercises
1. Write a condition that prints HIGH when temperature is at least 90, otherwise NORMAL.
2. Loop through the list [120, 150, 90, 200] and print each production value.
3. Create a dictionary for a pump with ID, pressure and status. Print the pressure.
4. Write a function that accepts tonnes per hour and hours and returns total tonnes.

## Module 03
- Exercises
1. Create a text file named shift_notes.txt and write one line describing a conveyor inspection.
2. Read a JSON file containing an equipment ID and status, then print both values.
3. Handle a user entering a non-numeric temperature without crashing.
4. Write a function that returns True when a temperature is between 0 and 120 inclusive; test the boundary values.

## Module 04
- Exercises
1. Create a Pump class with pump_id, pressure_bar and status attributes.
2. Add a method to the Pump class that returns LOW when pressure is below 5 bar, otherwise NORMAL.
3. Create two Conveyor objects and print their IDs and statuses.
4. Move your Motor class into equipment.py and import it into run_monitor.py.

## Module 05

`pip install pymodbus`

- Exercises
1. Explain the difference between an IP address and a TCP port.
2. Name the four common Modbus data areas: coils, discrete inputs, input registers and holding registers.
3. Why must you confirm register address and scaling before interpreting a value?
4. Describe the publisher, broker and subscriber roles in MQTT.
5. List three security controls for an industrial communication lab.

## Module 06

`pip install pandas`

- Exercises
1. Load a CSV file into a DataFrame and print its row count, columns and data types.
2. Convert a timestamp column to datetime and sort readings from oldest to newest.
3. Remove duplicate rows and report how many rows were removed.
4. Group measurements by equipment_id and calculate average temperature.
5. Explain why SQL parameters and least-privilege database accounts are important.

## Module 07

`pip install streamlit`

![alt text](image-1.png)

![alt text](image-2.png)

1. Create a Streamlit page that displays the title and a metric for the latest motor temperature.
2. Add an equipment selector that filters a DataFrame.
3. Explain the difference between a REST API and a dashboard.
4. Explain why an anomaly flag does not automatically mean equipment failure.
5. List two ways to reduce data leakage when training on time-series data.

## Module  08

- Exercises
1. Draw an architecture diagram showing data source, Python acquisition, validation, storage and dashboard.
2. Generate at least 100 simulated readings for one conveyor.
3. Implement a function that classifies temperature using documented training thresholds.
4. Store readings in CSV or SQL Server and show the latest 20 records.
5. Test disconnected source, missing temperature, invalid numeric value and stale timestamp cases.
6. Write a one-page handover note describing the system, tests, limitations and future improvements.




