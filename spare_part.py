"""Manage spare parts and stock for RepairHUB."""


class SparePart:
    """Store spare part details and manage inventory."""

    def __init__(self, part_id, part_name, price, quantity):
        self.part_id = part_id
        self.part_name = part_name

        # Price and stock cannot be negative
        if price < 0:
            raise ValueError("Price cannot be negative.")

        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")

        self.price = price
        self.quantity = quantity

    def display_part(self):
        """Display spare part information."""

        print("Part ID:", self.part_id)
        print("Part Name:", self.part_name)
        print("Price:", self.price, "SAR")
        print("Available Stock:", self.quantity)

    def add_stock(self, amount):
        """Add new stock to the inventory."""

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        self.quantity = self.quantity + amount

    def check_availability(self, amount):
        """Check whether the requested stock is available."""

        if amount <= 0:
            return False

        if amount <= self.quantity:
            return True
        else:
            return False

    def use_stock(self, amount):
        """Reduce stock when a spare part is used."""

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        # Check stock before removing any parts
        if self.check_availability(amount):
            self.quantity = self.quantity - amount
        else:
            raise ValueError("Insufficient stock available.")