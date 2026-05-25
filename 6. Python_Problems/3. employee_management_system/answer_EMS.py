#Employee Management System

class Employee:
    def __init__(self, id, name, base_salary, performance_score):
        self.id = id
        self.name = name
        self.base_salary =base_salary
        self.performance_score = performance_score


class HRManager:

    def analyze(self, employee):

        alerts ={}
        salary_report ={}
        hr_actions = {}
                
        for e in employee:

            if e.performance_score >= 80:
                level = "Excellent"
            
            elif e.performance_score >= 60:
                level = "Good"
            
            else:
                level = "Needs Improvements"
            
            alerts[e.id] = level
            salary_report[e.id] = self.salary_rules(e, level)
            hr_actions[e.id] = self.hr_action(level)

        return (alerts, salary_report, hr_actions)

    def salary_rules(self, employee, level):
        if level == "Excellent":
            final_salary = employee.base_salary * 1.2
        
        elif level == "Good":
            final_salary = employee.base_salary * 1.1
        
        else:
            final_salary = employee.base_salary

        return final_salary
        

    def hr_action(self, level):

        if level =="Excellent":
            return "Promote consideration"
        
        elif level == "Good":
            return "Maintain performance"
        
        else:
            return "Schedule training"

# -------------------------
# INPUT DATA
# -------------------------
employee_logs = [
    {"id": "E01", "name": "John", "base_salary": 5000, "performance_score": 85},
    {"id": "E02", "name": "Sara", "base_salary": 6000, "performance_score": 55},
    {"id": "E03", "name": "Mike", "base_salary": 4500, "performance_score": 95},
    {"id": "E04", "name": "Emma", "base_salary": 7000, "performance_score": 40}
]

employees = []

for log in employee_logs:

    emp = Employee(
        log["id"],
        log["name"],
        log["base_salary"],
        log["performance_score"]
    )

    employees.append(emp)

manager = HRManager()
alerts, salary_report, hr_actions = manager.analyze(employees)

print("=== PERFORMANCE LEVELS ===")
for k, v in alerts.items():
    print(k, ":", v)

print("\n=== SALARY REPORT ===")
for k, v in salary_report.items():
    print(k, ":", v)

print("\n=== HR ACTIONS ===")
for k, v in hr_actions.items():
    print(k, ":", v)