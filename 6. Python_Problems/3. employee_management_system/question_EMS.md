# 🚀 Employee Management System (OOP Interview Practice)

## 🧩 Scenario

A company manages employees and calculates their salary based on performance.

You need to design a system that:

- Stores employee information
- Calculates salary with bonus rules
- Identifies performance level
- Generates recommended actions for HR

---

## 👨‍💼 Employee Data

employee_logs = [

{
"id": "E01",
"name": "John",
"base_salary": 5000,
"performance_score": 85
},

{
"id": "E02",
"name": "Sara",
"base_salary": 6000,
"performance_score": 55
},

{
"id": "E03",
"name": "Mike",
"base_salary": 4500,
"performance_score": 95
},

{
"id": "E04",
"name": "Emma",
"base_salary": 7000,
"performance_score": 40
}

]

---

## 🏗 STEP 1 — Model System

Create classes:

● Employee  
● HRManager  

---

## 📊 STEP 2 — Detect Performance Levels

Rules:

performance_score >= 80  
→ Excellent

performance_score >= 60  
→ Good

performance_score < 60  
→ Needs Improvement

---

## 💰 STEP 3 — Salary Rules

Excellent  
→ +20% bonus

Good  
→ +10% bonus

Needs Improvement  
→ No bonus

---

## 📌 STEP 4 — HR Actions

Excellent  
→ "Promote consideration"

Good  
→ "Maintain performance"

Needs Improvement  
→ "Schedule training"

---

## 🔄 STEP 5 — System Behavior

- Process employee list
- Calculate final salary
- Generate performance report
- Suggest HR actions