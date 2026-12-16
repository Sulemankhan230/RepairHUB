# Customer invoices and payments for RepairHUB


class Invoice:
    """Represent a repair invoice."""

    def __init__(self, invoice_id, repair_job, labour_cost):
        self.invoice_id = invoice_id
        self.repair_job = repair_job

        if labour_cost < 0:
            raise ValueError("Labour cost cannot be negative.")

        self.labour_cost = labour_cost
        self.amount_paid = 0

        # Keep the original cost even if spare part prices change later
        self.parts_cost = repair_job.calculate_parts_cost()

    def calculate_total(self):
        """Calculate the total bill."""

        return self.parts_cost + self.labour_cost

    def record_payment(self, amount):
        """Record a customer payment."""

        if amount <= 0:
            raise ValueError("Invalid payment amount.")

        if amount > self.get_balance():
            raise ValueError("Payment exceeds the remaining balance.")

        self.amount_paid = self.amount_paid + amount

    def get_balance(self):
        """Calculate the unpaid amount."""

        return self.calculate_total() - self.amount_paid

    def display_invoice(self):
        """Display invoice details."""

        balance = self.get_balance()

        print("\nRepairHUB Invoice")
        print("Invoice ID:", self.invoice_id)
        print("Job ID:", self.repair_job.job_id)
        print("Customer:", self.repair_job.customer.name)
        print("Device:", self.repair_job.device)
        print("Parts cost:", self.parts_cost, "SAR")
        print("Labour cost:", self.labour_cost, "SAR")
        print("Total:", self.calculate_total(), "SAR")
        print("Paid:", self.amount_paid, "SAR")
        print("Balance:", balance, "SAR")

        if balance == 0:
            print("Status: Paid")
        elif self.amount_paid == 0:
            print("Status: Unpaid")
        else:
            print("Status: Partially Paid")
