class Inventory:
    def __init__(self):
        self.items = {}

    
    def add_item(self, item_id, item_name, stock_count, price):
        if item_id in self.items:
            print(f"Item {item_id} already exists. Use update_item instead.")
            return False
        self.items[item_id] = {
            "item_name": item_name,
            "stock_count": stock_count,
            "price": price,
        }
        return True

    
    def update_item(self, item_id, item_name=None, stock_count=None, price=None):
        if item_id not in self.items:
            print(f"Item {item_id} not found.")
            return False
        item = self.items[item_id]
        if item_name is not None:
            item["item_name"] = item_name
        if stock_count is not None:
            item["stock_count"] = stock_count
        if price is not None:
            item["price"] = price
        return True

   
    def check_item_details(self, item_id):
        item = self.items.get(item_id)
        if item is None:
            print(f"Item {item_id} not found.")
            return None
        print(f"ID: {item_id} | Name: {item['item_name']} | "
              f"Stock: {item['stock_count']} | Price: ${item['price']:.2f}")
        return item


if __name__ == "__main__":
    inventory = Inventory()

    inventory.add_item("I001", "Rice 2kg", 40, 3.20)
    inventory.add_item("I002", "Cooking Oil 1L", 25, 4.75)
    inventory.add_item("I003", "Sugar 1kg", 60, 1.90)

    inventory.check_item_details("I001")
    inventory.update_item("I001", stock_count=35, price=3.50)
    inventory.check_item_details("I001")
    inventory.check_item_details("I999")   