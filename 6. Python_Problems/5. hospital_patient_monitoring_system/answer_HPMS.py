# 🏥 Hospital Patient Monitoring System

class Patient:

    def __init__(self, id, name, heart_rate, oxygen_level):
        self.id = id
        self.name = name
        self.heart_rate = heart_rate
        self.oxygen_level = oxygen_level

class HospitalMonitor:

    def analyze(self, patient):
        reports = {}

        for p in patients:
            if p.heart_rate > 130 and p.oxygen_level < 90:
                status = "Critical Condition"

            elif p.heart_rate > 100:
                status = "High Heart Rate"

            elif p.oxygen_level < 95:
                status = "Low Oxygen"

            else:
                status = "Stable"

            action = self.get_action(status)

            reports[p.id] = {
                "name": p.name,
                "status": status,
                "action": action
            }
        
        return reports
    
    def get_action(self, status):

        if status == "Stable":
            return "Continue monitoring"

        elif status == "High Heart Rate":
            return "Check patient immediately"

        elif status == "Low Oxygen":
            return "Provide oxygen support"

        else:
            return "Emergency ICU transfer"
        

patient_logs = [
    {"id": "PT01", "name": "John", "heart_rate": 72, "oxygen_level": 98},
    {"id": "PT02", "name": "Sara", "heart_rate": 120, "oxygen_level": 92},
    {"id": "PT03", "name": "Mike", "heart_rate": 135, "oxygen_level": 85},
    {"id": "PT04", "name": "Emma", "heart_rate": 65, "oxygen_level": 99}
]

patients = []

for log in patient_logs:
    patient = Patient(
        log["id"],
        log["name"],
        log["heart_rate"],
        log["oxygen_level"]
    )
    patients.append(patient)

monitor = HospitalMonitor()
report = monitor.analyze(patients)

print("PATIENT REPORT\n")

for pid, data in report.items():
    print(pid, "->", data)




