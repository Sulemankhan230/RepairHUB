"""RepairHUB menu for customers, stock, repairs and invoices."""

from customer import Customer
from file_handler import load_data, save_data
from invoice import Invoice
from repair_job import RepairJob
from spare_part import SparePart


def find_record(records, key, number):
    """Find one saved record by its ID."""

    for record in records:
        if record[key] == number:
            return record

    return None


def read_number(prompt):
    """Read a whole number for an ID, quantity or price."""

    try:
        return int(input(prompt))
    except ValueError:
        raise ValueError("Please enter a whole number.")


def new_id(records, key, prompt):
    """Check that a new ID is positive and unused."""

    number = read_number(prompt)

    if number <= 0:
        raise ValueError("ID must be positive.")

    if find_record(records, key, number) is not None:
        raise ValueError("This ID already exists.")

    return number


def read_text(prompt):
    """Check that a description contains more than spaces."""

    text = input(prompt)

    for character in text:
        if character != " " and character != "\t":
            return text

    raise ValueError("Please enter a description.")


def find_customer(customers, customer_id):
    """Find a registered customer."""

    row = find_record(customers, "customer_id", customer_id)

    if row is None:
        raise ValueError("Customer not found.")

    return Customer(customer_id, row["name"], row["phone"])


def register_customer(customers):
    """Register a customer."""

    number = new_id(customers, "customer_id", "Enter customer ID: ")
    name = input("Enter customer name: ")
    phone = input("Enter phone number: ")

    owner = Customer(number, name, phone)

    customers.append({
        "customer_id": owner.customer_id,
        "name": owner.name,
        "phone": owner.phone
    })

    save_data("data/customers.json", customers)

    print("Customer registered successfully.")


def view_customers(customers):
    """Display registered customers."""

    if len(customers) == 0:
        print("No customers registered.")

    for row in customers:
        print()
        owner = Customer(row["customer_id"], row["name"], row["phone"])
        owner.display_customer()


def register_part(parts):
    """Add a new part to the inventory."""

    number = new_id(parts, "part_id", "Enter part ID: ")
    name = read_text("Enter part name: ")
    price = read_number("Enter price in SAR: ")
    quantity = read_number("Enter quantity: ")

    part = SparePart(number, name, price, quantity)

    parts.append({
        "part_id": part.part_id,
        "part_name": part.part_name,
        "price": part.price,
        "quantity": part.quantity
    })

    save_data("data/spare_parts.json", parts)

    print("Spare part registered successfully.")


def make_part(row):
    """Restore a stock item."""

    return SparePart(
        row["part_id"],
        row["part_name"],
        row["price"],
        row["quantity"]
    )


def view_parts(parts):
    """Show spare part prices and quantities."""

    if len(parts) == 0:
        print("No spare parts registered.")

    for row in parts:
        print()
        item = make_part(row)
        item.display_part()


def select_part(parts):
    """Find a spare part using its ID."""

    number = read_number("Enter spare part ID: ")
    row = find_record(parts, "part_id", number)

    if row is None:
        raise ValueError("Spare part not found.")

    return row


def add_stock(parts):
    """Increase the quantity of a registered part."""

    row = select_part(parts)
    item = make_part(row)

    amount = read_number("Enter quantity to add: ")
    item.add_stock(amount)

    row["quantity"] = item.quantity

    save_data("data/spare_parts.json", parts)

    print("Updated stock:", item.quantity)


def create_repair(customers, repairs):
    """Register a device for repair."""

    number = new_id(repairs, "job_id", "Enter repair job ID: ")
    customer_id = read_number("Enter customer ID: ")

    owner = find_customer(customers, customer_id)

    device = read_text("Enter device name: ")
    problem = read_text("Enter reported problem: ")

    job = RepairJob(number, owner, device, problem)

    repairs.append({
        "job_id": job.job_id,
        "customer_id": customer_id,
        "device": job.device,
        "problem": job.problem,
        "status": job.status,
        "parts_used": []
    })

    save_data("data/repairs.json", repairs)

    print("Repair job registered successfully.")


def select_repair(repairs):
    """Find a repair job using its ID."""

    number = read_number("Enter repair job ID: ")

    row = find_record(repairs, "job_id", number)

    if row is None:
        raise ValueError("Repair job not found.")

    return row


def restore_job(customers, row):
    """Load a repair job and its previously used parts."""

    owner = find_customer(customers, row["customer_id"])

    job = RepairJob(
        row["job_id"],
        owner,
        row["device"],
        row["problem"]
    )

    job.status = row["status"]

    # These parts were already deducted from inventory
    for used in row["parts_used"]:
        part = SparePart(
            used["part_id"],
            used["part_name"],
            used["price"],
            1
        )

        job.parts_used.append(part)

    return job


def view_repairs(customers, repairs):
    """Display repairs and their parts costs."""

    if len(repairs) == 0:
        print("No repair jobs registered.")

    for row in repairs:
        job = restore_job(customers, row)

        print("\nCustomer ID:", row["customer_id"])
        job.display_job()

        print("Total parts cost:", job.calculate_parts_cost(), "SAR")


def update_repair_status(customers, repairs, invoices):
    """Change the status of a repair job."""

    row = select_repair(repairs)
    job = restore_job(customers, row)

    print("Current status:", job.status)

    print("1. In Progress")
    print("2. Completed")
    print("3. Collected")

    choice = input("Select new status: ")

    if choice == "1":
        job.update_status("In Progress")

    elif choice == "2":
        job.update_status("Completed")

    elif choice == "3":

        if job.status == "Collected":
            print("This device has already been collected.")
            return

        if job.status != "Completed":
            print("Complete the repair before collection.")
            return

        # Find the invoice belonging to this repair
        invoice = find_record(invoices, "job_id", job.job_id)

        if invoice is None:
            print("Create an invoice before collection.")
            return

        bill = restore_invoice(customers, repairs, invoice)
        balance = bill.get_balance()

        if balance != 0:
            print("The invoice must be paid before collection.")
            print("Remaining balance:", balance, "SAR")
            return

        job.update_status("Collected")

    else:
        print("Invalid choice.")
        return

    row["status"] = job.status

    save_data("data/repairs.json", repairs)

    print("Status updated to:", job.status)


def assign_part(customers, repairs, parts):
    """Assign a spare part to a repair."""

    row = select_repair(repairs)
    job = restore_job(customers, row)

    if job.status != "In Progress":
        print("Repair must be in progress.")
        return

    stock = select_part(parts)

    item = make_part(stock)

    job.add_part(item)

    stock["quantity"] = item.quantity

    # Keep the price at the time of repair
    row["parts_used"].append({
        "part_id": item.part_id,
        "part_name": item.part_name,
        "price": item.price
    })

    save_data("data/spare_parts.json", parts)
    save_data("data/repairs.json", repairs)

    print("Spare part assigned successfully.")
    print("Remaining stock:", item.quantity)


def create_invoice(customers, repairs, invoices):
    """Create an invoice for a finished repair."""

    row = select_repair(repairs)
    job = restore_job(customers, row)

    if job.status != "Completed" and job.status != "Collected":
        print("Complete the repair before creating an invoice.")
        return

    # A repair should only have one invoice
    existing = find_record(invoices, "job_id", job.job_id)

    if existing is not None:
        print("This job already has invoice", existing["invoice_id"])
        return

    number = new_id(invoices, "invoice_id", "Enter invoice ID: ")

    labour = read_number("Enter labour cost in SAR: ")

    bill = Invoice(number, job, labour)

    invoices.append({
        "invoice_id": number,
        "job_id": job.job_id,
        "labour_cost": labour,
        "parts_cost": bill.parts_cost,
        "amount_paid": bill.amount_paid
    })

    save_data("data/invoices.json", invoices)

    bill.display_invoice()


def restore_invoice(customers, repairs, row):
    """Load a previously created invoice."""

    repair = find_record(repairs, "job_id", row["job_id"])

    if repair is None:
        raise ValueError("The repair for this invoice is missing.")

    job = restore_job(customers, repair)

    bill = Invoice(
        row["invoice_id"],
        job,
        row["labour_cost"]
    )

    # Use the original charges and previous payments
    bill.parts_cost = row["parts_cost"]
    bill.amount_paid = row["amount_paid"]

    return bill


def view_invoices(customers, repairs, invoices):
    """Display invoices and outstanding balances."""

    if len(invoices) == 0:
        print("No invoices recorded.")

    for row in invoices:
        bill = restore_invoice(customers, repairs, row)
        bill.display_invoice()


def record_payment(customers, repairs, invoices):
    """Record a customer payment."""

    number = read_number("Enter invoice ID: ")

    row = find_record(invoices, "invoice_id", number)

    if row is None:
        print("Invoice not found.")
        return

    bill = restore_invoice(customers, repairs, row)

    bill.display_invoice()

    if bill.get_balance() == 0:
        print("This invoice is already paid.")
        return

    amount = read_number("Enter payment in SAR: ")

    bill.record_payment(amount)

    row["amount_paid"] = bill.amount_paid

    save_data("data/invoices.json", invoices)

    print("Payment recorded.")

    bill.display_invoice()


def main():
    """Run the RepairHUB menu."""

    try:
        customers = load_data("data/customers.json")
        parts = load_data("data/spare_parts.json")
        repairs = load_data("data/repairs.json")
        invoices = load_data("data/invoices.json")

    except ValueError as error:
        print(error)
        return

    except OSError as error:
        print(error)
        return

    while True:
        print("\nRepairHUB")
        print("1. Register Customer")
        print("2. View Customers")
        print("3. Register Spare Part")
        print("4. View Spare Parts")
        print("5. Add Stock")
        print("6. Create Repair Job")
        print("7. View Repair Jobs")
        print("8. Update Repair Status")
        print("9. Assign Spare Part")
        print("10. Create Invoice")
        print("11. View Invoices")
        print("12. Record Payment")
        print("13. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                register_customer(customers)

            elif choice == "2":
                view_customers(customers)

            elif choice == "3":
                register_part(parts)

            elif choice == "4":
                view_parts(parts)

            elif choice == "5":
                add_stock(parts)

            elif choice == "6":
                create_repair(customers, repairs)

            elif choice == "7":
                view_repairs(customers, repairs)

            elif choice == "8":
                update_repair_status(customers, repairs, invoices)

            elif choice == "9":
                assign_part(customers, repairs, parts)

            elif choice == "10":
                create_invoice(customers, repairs, invoices)

            elif choice == "11":
                view_invoices(customers, repairs, invoices)

            elif choice == "12":
                record_payment(customers, repairs, invoices)

            elif choice == "13":
                print("Closing RepairHUB.")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()