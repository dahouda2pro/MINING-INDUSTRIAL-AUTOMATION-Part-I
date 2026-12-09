equipment = [
    {"id": "CV001", "temperature": 78.5, "status": "RUNNING"},
    {"id": "P001", "temperature": 92.0, "status": "RUNNING"},
    {"id": "CV002", "temperature": 35.0, "status": "STOPPED"},
]

def classify_temperature(temp_c):
    if temp_c >= 90:
        return "HIGH"
    elif temp_c >= 75:
        return "WARNING"
    else:
        return "NORMAL"

for asset in equipment:
    condition = classify_temperature(asset["temperature"])
    print(asset["id"], asset["status"], condition)

print(asset)