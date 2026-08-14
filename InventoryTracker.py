# Final Exam AIDI 2004 - Amanbhai Vhora

class InventoryTracker:
    def __init__(self):
        self.inventory = {}

    def addItem(self, name, quantity):
        """Adds a new item with the given quantity to the inventory."""
        self.inventory[name] = quantity
        print(f"Added {quantity} of '{name}' to inventory.")

    def updateStock(self, item_name, new_quantity):
        """
        Updates the stock quantity for an existing inventory item.
        If the item does not exist, it will be added with the new quantity.
        """
        self.inventory[item_name] = new_quantity
        print(f"Updated '{item_name}' to quantity {new_quantity}.")