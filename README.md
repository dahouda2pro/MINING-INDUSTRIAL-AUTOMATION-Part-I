# MINING-INDUSTRIAL-AUTOMATION-Part-I
Beginner to Applied Industrial Automation

## Recommended development environment
Use Ubuntu Server 24.04 for development, with access from your Windows computer through SSH or VS Code Remote SSH. A local computer can also be used for the first lessons.

`sudo apt update
sudo apt install -y python3 python3-pip python3-venv git
python3 -m venv .venv_lab
source .venv_lab/bin/activate
python --version
`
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
