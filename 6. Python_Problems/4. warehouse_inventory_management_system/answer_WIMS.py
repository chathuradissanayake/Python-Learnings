# 📦 Warehouse Inventory Monitoring System

class Product:

    def __init__(self, id, name, stock, minimum_stock):
        self.id = id
        self.name = name
        self.stock = stock
        self.minimum_stock = minimum_stock

class InventoryManager:

    def analyze (self, products):

        alerts = {}
        actions = {}

        for p in products:

            if p.stock > p.minimum_stock:
                stock_state = "Healthy"

            elif p.stock == p.minimum_stock:
                stock_state = "Low Stock"

            elif p.stock < p.minimum_stock:
                stock_state = "Restock Required"
            
            elif p.stock == 0:
                stock_state = "Out Of Stock"

            alerts[p.id] = stock_state
            actions[p.id] = self.get_action(stock_state)

        return (alerts, actions)

    def get_action(self, stock_state):
        if stock_state == "Healthy":
            return "Continue selling"
        
        elif stock_state == "Low Stock":
            return "Prepare restock"
        
        elif stock_state == "Restock Required":
            return "Order inventory"
        
        else:
            return "Urgent restock"
        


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

products = []

for log in product_logs:

    product = Product(log["id"], log["name"], log["stock"], log["minimum_stock"])

    products.append(product)


manager = InventoryManager()
alerts, actions = manager.analyze(products)

print(f"Alerts: {alerts}")
print(f"\nActions: {actions}")
