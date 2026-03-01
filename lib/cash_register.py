#!/usr/bin/env python3

#!/usr/bin/env python3

class CashRegister:
    
    def __init__(self, discount=0):
        # Set discount with validation
        self.discount = discount
        # Initialize total to 0
        self._total = 0
        # Initialize empty items list
        self._items = []
        # Initialize empty transactions list
        self._previous_transactions = []
    
    # Property for discount with validation
    @property
    def discount(self):
        return self._discount
    
    @discount.setter
    def discount(self, value):
        # Check if discount is valid integer between 0-100
        if isinstance(value, int) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")
            self._discount = 0
    
    # Property for total
    @property
    def total(self):
        return self._total
    
    @total.setter
    def total(self, value):
        self._total = value
    
    # Property for items
    @property
    def items(self):
        return self._items
    
    # Property for previous_transactions
    @property
    def previous_transactions(self):
        return self._previous_transactions
    
    # Add item to register
    def add_item(self, item, price, quantity=1):
        # Add price to total
        self._total += price * quantity
        # Add items to list
        for i in range(quantity):
            self._items.append(item)
        # Save transaction
        self._previous_transactions.append({"item": item, "price": price, "quantity": quantity})
    
    # Apply discount to total
    def apply_discount(self):
        if self._discount == 0:
            print("There is no discount to apply.")
        else:
            # Calculate discount
            self._total = self._total * (1 - self._discount / 100)
            print(f"After the discount, the total comes to ${int(self._total)}.")
    
    # Void last transaction
    def void_last_transaction(self):
        if len(self._previous_transactions) == 0:
            print("There is no transaction to void.")
        else:
            # Get last transaction
            last = self._previous_transactions.pop()
            # Subtract from total
            self._total -= last["price"] * last["quantity"]
            # Remove items from list
            for i in range(last["quantity"]):
                self._items.remove(last["item"])
