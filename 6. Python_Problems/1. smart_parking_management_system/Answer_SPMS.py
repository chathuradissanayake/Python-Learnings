# Smart Parking Management System

class ParkingSlot:
    def __init__(self, slot, occupied, hours):
        self.slot = slot
        self.occupied = occupied
        self.hours = hours


class ParkingManager:
    def analyze(self, slots):

        alerts={}
        actions={}

        for s in slots:

            issues =[]

            if s.occupied:
                issues.append("occupied")
            else:
                issues.append("available")

            if s.hours > 10:
                issues.append("overtime")
            
            if s.occupied and s.hours > 10:
                issues.append("violation")

            alerts[s.slot] = issues

            actions[s.slot] = self.get_action(issues)

        return (alerts, actions)



    def get_action(self, issues):
        
        if "violation" in issues:
            return ("Issue Panalty")
        
        elif "overtime" in issues:
            return ("Send Reminder")
        
        elif "occupied" in issues:
            return ("Show park duration")
        
        else:
            return ("Allow new Car")
        

parking_logs=[

{
"slot":"P01",
"occupied":True,
"hours":3
},

{
"slot":"P02",
"occupied":False,
"hours":0
},

{
"slot":"P03", 
"occupied":True,
"hours":8
},

{
"slot":"P04",
"occupied":True,
"hours":12
}

]

slots=[]

for log in parking_logs:

    slot = ParkingSlot( log["slot"], log["occupied"], log["hours"]) 
    slots.append(slot)

manager = ParkingManager()

alerts, actions=( manager.analyze(slots))

print(alerts)
print()
print(actions)