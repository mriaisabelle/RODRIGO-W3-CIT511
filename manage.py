class Order:
    def __init__(self, customer, item, quantity, price):
        self.customer = customer
        self.item = item
        self.quantity = quantity
        self.price = price

    def total(self):
        return self.quantity * self.price

    def can_order(self):
        return 0 < self.quantity <= 10

    def __str__(self):
        return (
            f"{self.customer}: {self.quantity} x {self.item} "
            f"(${self.total():.2f})"
        )

    def to_dict(self):
        return {
            "customer": self.customer,
            "item": self.item,
            "quantity": self.quantity,
            "price": self.price,
        }


orders = [
    Order("Isabelle", "keyboard", 2, 49.99),
    Order("Nick", "mouse", 3, 19.50),
    Order("Bless", "notebook", 11, 2.25),
]

for order in orders:
    print(f"Order: {order}")
    print(f"Dictionary: {order.to_dict()}")

valid_order = orders[0]
invalid_order = orders[2]
print(f"\nValid order accepted: {valid_order.can_order()}")
print(f"Invalid order accepted: {invalid_order.can_order()}")

assert valid_order.can_order()
assert not invalid_order.can_order()