# Final Exam AIDI 2004 - Amanbhai Vhora

class InventoryTracker:
    def __init__(self):
        self.inventory = {}

    def addItem(self, name, quantity):
        """Adds a new item with the given quantity to the inventory."""
        self.inventory[name] = quantity
        print(f"Added {quantity} of '{name}' to inventory.")