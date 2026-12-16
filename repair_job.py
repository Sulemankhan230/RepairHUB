# Manage repair jobs for RepairHUB


class RepairJob:
    """Store device information and track repair progress."""

    def __init__(self, job_id, customer, device, problem):
        self.job_id = job_id
        self.customer = customer
        self.device = device
        self.problem = problem

        # Every new repair starts as pending
        self.status = "Pending"

        # No spare parts have been used yet
        self.parts_used = []

    def display_job(self):
        """Display repair job information."""

        print("Job ID:", self.job_id)
        print("Customer:", self.customer.name)
        print("Device:", self.device)
        print("Problem:", self.problem)
        print("Status:", self.status)

        if len(self.parts_used) == 0:
            print("No spare parts used.")
        else:
            print("Spare parts used:")

            for part in self.parts_used:
                print(part.part_name, "-", part.price, "SAR")

    def update_status(self, new_status):
        """Update the repair status in the correct order."""

        if self.status == "Pending" and new_status == "In Progress":
            self.status = new_status

        elif self.status == "In Progress" and new_status == "Completed":
            self.status = new_status

        elif self.status == "Completed" and new_status == "Collected":
            self.status = new_status

        else:
            raise ValueError("Invalid repair status change.")

    def add_part(self, part):
        """Use a spare part during a repair."""

        # Parts can only be added during an active repair
        if self.status != "In Progress":
            raise ValueError("Repair must be in progress.")

        # Reduce inventory before recording the part
        part.use_stock(1)
        self.parts_used.append(part)

    def calculate_parts_cost(self):
        """Calculate the total cost of spare parts."""

        total = 0

        for part in self.parts_used:
            total = total + part.price

        return total
