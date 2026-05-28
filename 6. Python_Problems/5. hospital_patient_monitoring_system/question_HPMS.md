# 🏥 Hospital Patient Monitoring System

## 🧩 Scenario

A hospital monitors patients and their health conditions.

The system should:

- Store patient information
- Detect patient risk levels
- Recommend medical actions
- Generate monitoring reports

---

# 👨‍⚕ Patient Data

patient_logs = [

{
"id": "PT01",
"name": "John",
"heart_rate": 72,
"oxygen_level": 98
},

{
"id": "PT02",
"name": "Sara",
"heart_rate": 120,
"oxygen_level": 92
},

{
"id": "PT03",
"name": "Mike",
"heart_rate": 135,
"oxygen_level": 85
},

{
"id": "PT04",
"name": "Emma",
"heart_rate": 65,
"oxygen_level": 99
}

]

---

# 🏗 STEP 1 — Model System

Create classes:

● Patient  
● HospitalMonitor  

---

# 📊 STEP 2 — Detect Health Conditions

Rules:

heart_rate > 100  
→ High Heart Rate

oxygen_level < 95  
→ Low Oxygen

heart_rate > 130 AND oxygen_level < 90  
→ Critical Condition

Otherwise  
→ Stable

---

# 🚑 STEP 3 — Recommend Actions

Stable  
→ Continue monitoring

High Heart Rate  
→ Check patient immediately

Low Oxygen  
→ Provide oxygen support

Critical Condition  
→ Emergency ICU transfer

---

# 📋 STEP 4 — Generate Reports

Output example:

{
"PT02": {
"status": "High Heart Rate",
"action": "Check patient immediately"
}
}

---

# 🔄 STEP 5 — Dynamic Updates

Simulate:

- New patient readings
- Detect status changes
- Print alerts if patient becomes Critical

---

# 🎯 Expected Concepts

- OOP
- Class & Object
- Constructor
- Business Rules
- Composition
- Dictionary Reports
- Condition Logic
- Looping