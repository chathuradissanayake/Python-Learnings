# Library Management System

## Scenario

A library manages books and allows students to borrow them.

You need to design a system that:

- Stores book information
- Tracks availability
- Allows borrowing logic
- Recommends actions based on book status

---

## Book Data

book_logs = [

{
"id": "B01",
"title": "Python Basics",
"available": True,
"borrow_days": 0
},

{
"id": "B02",
"title": "Data Structures",
"available": False,
"borrow_days": 12
},

{
"id": "B03",
"title": "Algorithms",
"available": False,
"borrow_days": 3
},

{
"id": "B04",
"title": "OOP Concepts",
"available": True,
"borrow_days": 0
}

]

---

## STEP 1 — Model System

Create classes:

● Book  
● LibraryManager  

---

## STEP 2 — Detect Conditions

Rules:

available=True  
→ Available

available=False  
→ Borrowed

borrow_days > 10  
→ Overdue

available=False AND borrow_days > 10  
→ Fine Required

---

## STEP 3 — Recommend Actions

Available  
→ Allow borrowing

Borrowed  
→ Show return date

Overdue  
→ Send reminder

Fine Required  
→ Charge penalty

---

## STEP 4 — Dynamic Behavior

- Process list of books
- Detect status changes
- Print alerts and actions