# Smart Parking Management System

## Scenario

A shopping mall has multiple parking slots.

Cars enter and leave the parking area.

Build a Parking Management System that tracks parking status and suggests actions.

---

## Parking Data

parking_logs = [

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

---

## STEP 1 — Model System

Create classes:

● ParkingSlot

● ParkingManager

---

## STEP 2 — Detect Conditions

Rules:

occupied=True
↓

Occupied

occupied=False
↓

Available

hours > 10
↓

Overtime

occupied=True and hours>10
↓

Violation

Example:

{
"P04":
[
"Occupied",
"Overtime",
"Violation"
]
}

---

## STEP 3 — Recommend Actions

Occupied
↓

Show parked duration

Available
↓

Allow new car

Overtime
↓

Send reminder

Violation
↓

Issue penalty

Example:

{
"P01":"Show parked duration",
"P02":"Allow new car",
"P04":"Issue penalty"
}

---

## STEP 4 — Dynamic Update

Read updated logs.

Update slot status.

Print alerts if slot becomes Violation.