# 📦 Warehouse Inventory Monitoring System

## 🧩 Scenario

A warehouse stores products and monitors stock levels.

The warehouse system should:

- Store product information
- Detect stock problems
- Recommend actions
- Generate inventory reports

---

## 📦 Product Data

product_logs = [

{
"id": "P01",
"name": "Keyboard",
"stock": 120,
"minimum_stock": 50
},

{
"id": "P02",
"name": "Mouse",
"stock": 20,
"minimum_stock": 30
},

{
"id": "P03",
"name": "Monitor",
"stock": 0,
"minimum_stock": 10
},

{
"id": "P04",
"name": "Laptop",
"stock": 8,
"minimum_stock": 8
}

]

---

## 🏗 STEP 1 — Model System

Create classes:

● Product  
● InventoryManager  

---

## 📊 STEP 2 — Detect Inventory Conditions

Rules:

stock > minimum_stock  
→ Healthy

stock == minimum_stock  
→ Low Stock

stock < minimum_stock  
→ Restock Required

stock == 0  
→ Out Of Stock

---

## 🚚 STEP 3 — Recommend Actions

Healthy  
→ Continue selling

Low Stock  
→ Prepare restock

Restock Required  
→ Order inventory

Out Of Stock  
→ Urgent restock

---

## 📋 STEP 4 — Inventory Report

Generate:

{
"P01": {
"status": "Healthy",
"action": "Continue selling"
}
}

---

## 🔄 STEP 5 — Dynamic Updates

Simulate:

- New stock updates
- Detect status changes
- Print alerts if stock becomes Out Of Stock

---

## 🎯 Expected Concepts

- OOP
- Class & Object
- Constructor
- Business Rules
- Composition
- Dictionary Reports
- Looping
- Condition Logic