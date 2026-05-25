# 🧠 OOP / System Design Problem Solving Guide (Beginner → Interview Style)

Use this whenever you get questions like:

- Build a Hotel Management System
- Design a Maintenance Bot
- Create a Banking System
- Build a Library System
- Design ATM Software
- Student Management System
- Ecommerce System
- Inventory Management System

---

# Rule 0 — DO NOT CODE FIRST

❌ Wrong Approach

```text
Read question
↓

Start coding immediately
↓

Get stuck
```

---

✅ Correct Approach

```text
Read
↓

Think
↓

Break problem
↓

Design
↓

Code
```

---

# STEP 1 — Identify OBJECTS (Find Nouns)

### Ask:

> What are the real-world things in this problem?

Usually nouns become classes.

Example:

Question:

```text
Factory
Machine
Maintenance Bot
Logs
```

Extract:

```text
Machine
MaintenanceBot
```

---

## Template

```text
OBJECTS

Object1
Object2
Object3
```

---

## Convert to Classes

```python
class Object1:
    pass

class Object2:
    pass
```

---

# STEP 2 — Find ATTRIBUTES (Object Data)

### Ask:

> What information should each object remember?

Example:

```text
Machine

id
temperature
vibration
status
```

---

## Template

```text
ATTRIBUTES

Object

attribute1
attribute2
attribute3
```

---

## Convert to Constructor

```python
class Object:

    def __init__(
        self,
        a,
        b,
        c
    ):
        self.a=a
        self.b=b
        self.c=c
```

---

# STEP 3 — Find METHODS (Find Verbs)

### Ask:

> What actions happen?

Verbs usually become methods.

Example:

Question:

```text
monitor

detect

recommend
```

Convert:

```text
monitor()

detect()

recommend()
```

---

## Template

```text
METHODS

method1()

method2()

method3()
```

---

## Convert

```python
class Service:

    def action(self):
        pass
```

---

# STEP 4 — Find RELATIONSHIPS

### Ask:

> Which object works with another?

Common Relationships:

---

## HAS-A → Composition

Example:

```text
Car HAS Engine

Hotel HAS Rooms
```

Code:

```python
class Car:

    def __init__(self):

        self.engine=Engine()
```

---

## IS-A → Inheritance

Example:

```text
Dog IS Animal
```

Code:

```python
class Dog(Animal):
```

---

## Draw Relationship

```text
System

↓

Object

↓

Object
```

---

# STEP 5 — Find BUSINESS RULES

### Ask:

> What conditions control behavior?

Example:

```text
temperature>100

↓

Overheated
```

---

## Template

```text
RULES

Condition

↓

Result
```

---

## Convert

```python
if condition:
    do_something()
```

---

# STEP 6 — Find INPUT

### Ask:

> Where does data come from?

Common Inputs:

```text
List

Dictionary

File

API

Database

User Input
```

---

## Template

```text
INPUT

data
```

Example:

```python
logs=[]
```

---

# STEP 7 — Find OUTPUT

### Ask:

> What should final answer look like?

Examples:

```text
Alert

Action

Report

Status

Summary
```

---

## Template

```text
OUTPUT

result
```

Example:

```python
alerts={}
```

---

# STEP 8 — Design FLOW

### Ask:

> In what order does data move?

Template:

```text
Input

↓

Objects

↓

Business Logic

↓

Output
```

Example:

```text
Logs

↓

Machine

↓

MaintenanceBot

↓

Alerts

↓

Actions
```

---

# STEP 9 — Think About EDGE CASES

### Ask:

> What can break?

Checklist:

```text
Null values

Empty input

Duplicate IDs

Invalid values

Negative values

Missing fields
```

Example:

```python
if value is None:
```

---

# STEP 10 — Think About SCALABILITY

### Ask:

> What if data grows?

Examples:

```text
100 Machines

1000 Users

1 Million Orders
```

Think:

```text
Reuse

Methods

Classes

Separation
```

---

# STEP 11 — Build CODE STRUCTURE

Template:

```python
class Object:

    def __init__(self):
        pass


class Service:

    def process(self):
        pass


data=[]

objects=[]

service=Service()

service.process()
```

---

# UNIVERSAL MIND MAP

```text
QUESTION

↓

OBJECTS

↓

ATTRIBUTES

↓

METHODS

↓

RELATIONSHIPS

↓

RULES

↓

INPUT

↓

OUTPUT

↓

FLOW

↓

EDGE CASES

↓

CODE
```

---

# Interview Thinking Process

When interviewer gives question:

DO THIS:

```text
1 Read carefully

2 Identify objects

3 Identify attributes

4 Identify methods

5 Draw relationships

6 Write rules

7 Define input/output

8 Draw flow

9 Think edge cases

10 Start coding
```

---

# Example (Maintenance Bot)

```text
OBJECTS

Machine
MaintenanceBot


ATTRIBUTES

id
temperature
vibration


METHODS

analyze()

get_action()


RELATIONSHIP

Bot HAS Machines


RULES

temp>100

↓

Overheated


INPUT

logs


OUTPUT

alerts


FLOW

logs

↓

machines

↓

bot

↓

result
```

---

# Final Rule

```text
THINK FIRST

DESIGN SECOND

CODE THIRD
```

That habit is what turns coding into engineering.