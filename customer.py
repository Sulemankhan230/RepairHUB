"""Manage customer details for RepairHUB."""


class Customer:
    """Store and manage customer information."""

    def __init__(self, customer_id, name, phone):
        self.customer_id = customer_id

        # Check customer details during registration
        self.update_name(name)
        self.update_phone(phone)

    def display_customer(self):
        """Display the customer's information."""

        print("Customer ID:", self.customer_id)
        print("Customer Name:", self.name)
        print("Phone Number:", self.phone)

    def update_name(self, new_name):
        """Update the customer's name."""

        # Remove extra spaces before the name
        while len(new_name) > 0 and new_name[0] == " ":
            new_name = new_name[1:]

        # Remove extra spaces after the name
        while len(new_name) > 0 and new_name[-1] == " ":
            new_name = new_name[:-1]

        if new_name == "":
            raise ValueError("Customer name cannot be empty.")

        self.name = new_name

    def update_phone(self, new_phone):
        """Update the customer's phone number."""

        if self.validate_phone(new_phone):
            # Keep the phone as text to preserve the first zero
            self.phone = new_phone
        else:
            raise ValueError("Enter a valid 10-digit phone number.")

    def validate_phone(self, phone):
        """Check the length and digits of a phone number."""

        if len(phone) != 10:
            return False

        # Check each character individually
        for digit in phone:
            if digit not in "0123456789":
                return False

        return True