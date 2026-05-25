# Library Management System

class Book:

    def __init__(self, id, title, available, borrow_days):
        self.id = id
        self.title = title
        self.available = available
        self.borrow_days = borrow_days


class LibraryManager:

    def analyze(self, books):
        alerts ={}
        actions = {}

        for b in books:
            issues=[]

            if (b.available ==False) and (b.borrow_days > 10):
                issues.append("Fine Required")

            elif b.available ==True:
                issues.append("Available")

            elif b.available == False:
                issues.append("Borrowed")

            elif b.borrow_days > 10:
                issues.append("Overdue")

            alerts[b.id] = issues
            actions[b.id] = self.get_action(issues)

        return (alerts, actions)


    def get_action(self, issues):

        if "Available" in issues:
            return "Allow Borrowing"
        
        elif "Borrowed" in issues:
            return "Show return Date"
        
        elif "Overdue" in issues:
            return "Send reminder"
        
        elif "Fine Required" in issues:
            return "Charge penalty"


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

books =[]

for log in book_logs:
    book = Book(log["id"], log["title"], log["available"], log["borrow_days"])
    books.append(book)


manager = LibraryManager()
alerts, actions = manager.analyze(books)

print(f"Alerts: {alerts}")
print(f"\nActions: {actions}")

