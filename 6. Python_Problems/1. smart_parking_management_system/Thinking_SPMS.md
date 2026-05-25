# 🧠 Thinking Process — Smart Parking Management System

> Goal:
> Learn HOW to think before coding.

Do NOT start writing code immediately.

Follow these steps.

---

# STEP 0 — Understand the Problem

Read the question completely.

Ask:

```text
What is happening in real life?
```

Scenario:

```text
Cars enter parking

↓

Parking system tracks slots

↓

System detects issues

↓

System recommends actions
```

So this is:

```text
Monitoring System
```

---

# STEP 1 — Find OBJECTS (Find Nouns)

Technique:

Underline nouns.

Question contains:

```text
Parking Slot

Parking Manager

Parking Logs

Car
```

Now ask:

```text
Which objects should become classes?
```

Result:

```text
ParkingSlot

ParkingManager
```

Ignore logs because logs are input data.

---

## Mind Map

```text
System

│

├── ParkingSlot

└── ParkingManager
```

---

## Thinking

```text
ParkingSlot
stores data

ParkingManager
processes data
```

---

# STEP 2 — Find ATTRIBUTES (Object Data)

Technique:

Ask:

```text
What information should each object remember?
```

Question says:

```text
slot

occupied

hours
```

These become attributes.

---

## Mind Map

```text
ParkingSlot

│

├── slot

├── occupied

└── hours
```

---

## Thinking

Example:

```text
P01

occupied=True

hours=3
```

This becomes one object.

---

# STEP 3 — Find METHODS (Actions / Verbs)

Technique:

Ask:

```text
What actions happen?
```

Question says:

```text
track

detect

recommend

update
```

Now ask:

```text
Who should perform them?
```

ParkingSlot?

No.

ParkingManager?

Yes.

---

## Mind Map

```text
ParkingManager

│

├── analyze()

├── detect()

└── get_action()
```

---

## Thinking

```text
Slots contain data

Manager performs logic
```

---

# STEP 4 — Find RELATIONSHIPS

Technique:

Ask:

```text
How do objects connect?
```

Question says:

```text
Manager controls slots
```

Meaning:

```text
ParkingManager

HAS

ParkingSlots
```

Relationship:

```text
Composition
```

---

## Mind Map

```text
ParkingManager

↓

ParkingSlot

ParkingSlot

ParkingSlot
```

---

## Thinking

Manager receives many slots.

---

# STEP 5 — Find RULES (Business Logic)

Technique:

Ask:

```text
What conditions control behavior?
```

Question:

```text
occupied=True
↓

Occupied
```

```text
occupied=False
↓

Available
```

```text
hours>10
↓

Overtime
```

```text
occupied=True
AND
hours>10
↓

Violation
```

---

## Mind Map

```text
Rules


occupied=True

↓

Occupied



occupied=False

↓

Available



hours>10

↓

Overtime



both

↓

Violation
```

---

## Thinking

Rules become:

```python
if

elif

else
```

---

# STEP 6 — Find INPUT

Technique:

Ask:

```text
Where does data come from?
```

Question gives:

```text
parking_logs
```

Input:

```text
List of dictionaries
```

---

## Mind Map

```text
parking_logs

↓

ParkingSlot objects
```

---

## Thinking

Raw data

↓

Objects

---

# STEP 7 — Find OUTPUT

Technique:

Ask:

```text
What should final answer look like?
```

Question shows:

```text
Alerts

Actions
```

Output:

```text
Dictionary
```

---

## Mind Map

```text
Slot

↓

Issues

↓

Action
```

Example:

```text
P04

↓

Violation

↓

Issue penalty
```

---

# STEP 8 — Build FLOW

Technique:

Ask:

```text
How does data move?
```

---

## Mind Map

```text
parking_logs

↓

ParkingSlot Objects

↓

ParkingManager

↓

Analyze

↓

Alerts

↓

Actions
```

---

## Thinking

Input

↓

Processing

↓

Output

---

# STEP 9 — Think About EDGE CASES

Technique:

Ask:

```text
What can break?
```

Checklist:

```text
hours=None

slot missing

negative hours

empty logs

duplicate slot IDs
```

Example:

```python
if hours is None:
```

---

# STEP 10 — Convert Design → Code

Only now start coding.

Order:

```text
Create Classes

↓

Create Constructor

↓

Create Methods

↓

Build Rules

↓

Process Input

↓

Generate Output
```

---

# FINAL MIND MAP

```text
Smart Parking System


1 OBJECTS
│
├ ParkingSlot
└ ParkingManager


2 ATTRIBUTES
│
├ slot
├ occupied
└ hours


3 METHODS
│
├ analyze()
└ get_action()


4 RELATIONSHIP
│
Manager
HAS
Slots


5 RULES
│
occupied=True
↓

Occupied


hours>10
↓

Overtime


both
↓

Violation


6 INPUT
│
parking_logs


7 OUTPUT
│
alerts

actions


8 FLOW
│
logs
↓

objects
↓

manager
↓

result


9 EDGE CASES
│
None

missing values

empty input
```

---

# Universal Rule

```text
THINK

↓

DESIGN

↓

CODE
```

This process works for most beginner OOP / backend interview questions.