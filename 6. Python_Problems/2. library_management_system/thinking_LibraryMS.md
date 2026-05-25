# 🧠 Thinking Process — Library Management System

> Goal:
> Learn how to THINK before coding.

Do NOT write code first.

Follow the steps.

---

# STEP 0 — Understand the Problem

Read the whole question.

Ask:

```text
What happens in real life?
```

Scenario:

```text
Library stores books

↓

Students borrow books

↓

System tracks borrowing

↓

System detects overdue books

↓

System recommends actions
```

This is:

```text
Monitoring + Management System
```

---

# STEP 1 — Find OBJECTS (Find Nouns)

Technique:

Underline nouns.

Question contains:

```text
Library

Book

Library Manager

Student
```

Now ask:

```text
Which ones should become classes?
```

Result:

```text
Book

LibraryManager
```

(Student is not required unless borrowing behavior is modeled.)

---

## Mind Map

```text
System

│

├── Book

└── LibraryManager
```

---

## Thinking

```text
Book
stores data

LibraryManager
controls business logic
```

---

# STEP 2 — Find ATTRIBUTES (Object Data)

Technique:

Ask:

```text
What information should each object remember?
```

Question provides:

```text
id

title

available

borrow_days
```

These become attributes.

---

## Mind Map

```text
Book

│

├── id

├── title

├── available

└── borrow_days
```

---

## Thinking

Example:

```text
B02

Data Structures

available=False

borrow_days=12
```

One book becomes one object.

---

# STEP 3 — Find METHODS (Actions / Verbs)

Technique:

Ask:

```text
What actions happen?
```

Question says:

```text
borrow

track

recommend

check
```

Now ask:

```text
Who should perform them?
```

Book?

No.

LibraryManager?

Yes.

---

## Mind Map

```text
LibraryManager

│

├── analyze()

├── detect()

└── get_action()
```

---

## Thinking

```text
Book

↓

Stores information


LibraryManager

↓

Processes information
```

---

# STEP 4 — Find RELATIONSHIPS

Technique:

Ask:

```text
How do objects connect?
```

Question:

```text
LibraryManager manages books
```

Meaning:

```text
LibraryManager

HAS

Books
```

Relationship:

```text
Composition
```

---

## Mind Map

```text
LibraryManager

↓

Book

Book

Book
```

---

## Thinking

Manager receives multiple books.

---

# STEP 5 — Find RULES (Business Logic)

Technique:

Ask:

```text
What conditions control behavior?
```

Question:

```text
available=True
↓

Available
```

```text
available=False
↓

Borrowed
```

```text
borrow_days>10
↓

Overdue
```

```text
available=False

AND

borrow_days>10

↓

Fine Required
```

---

## Mind Map

```text
Rules


available=True

↓

Available



available=False

↓

Borrowed



borrow_days>10

↓

Overdue



both

↓

Fine Required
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

Question provides:

```text
book_logs
```

Input type:

```text
List of dictionaries
```

---

## Mind Map

```text
book_logs

↓

Book Objects
```

---

## Thinking

Raw data

↓

Objects

↓

Logic
```

---

# STEP 7 — Find OUTPUT

Technique:

Ask:

```text
What should final result look like?
```

Question asks for:

```text
Alerts

Actions
```

---

## Mind Map

```text
Book

↓

Status

↓

Action
```

Example:

```text
B02

↓

Overdue

↓

Send reminder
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
book_logs

↓

Book Objects

↓

LibraryManager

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
borrow_days=None

negative days

missing title

duplicate IDs

empty logs
```

Example:

```python
if borrow_days is None:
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
Library Management System


1 OBJECTS
│
├ Book
└ LibraryManager


2 ATTRIBUTES
│
├ id
├ title
├ available
└ borrow_days


3 METHODS
│
├ analyze()
└ get_action()


4 RELATIONSHIP
│
LibraryManager
HAS
Books


5 RULES
│
available=True
↓

Available


borrow_days>10
↓

Overdue


both
↓

Fine Required


6 INPUT
│
book_logs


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

This same thinking process works for most beginner OOP interview questions.