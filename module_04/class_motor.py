class Motor:
    def __init__(self, motor_id, temperature_c, status):
        self.motor_id = motor_id
        self.temperature_c = temperature_c
        self.status = status

    def temperature_condition(self):
        if self.temperature_c >= 90:
            return "HIGH"
        elif self.temperature_c >= 75:
            return "WARNING"
        return "NORMAL"

    def report(self):
        return (
            f"{self.motor_id}: {self.status}, "
            f"{self.temperature_c} C, "
            f"{self.temperature_condition()}"
        )

motor_a = Motor("M001", 72.0, "RUNNING")
motor_b = Motor("M002", 94.0, "RUNNING")

print(motor_a.report())
print(motor_b.report())
