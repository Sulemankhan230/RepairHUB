"""Testing RepairHUB classes."""

from customer import Customer
from spare_part import SparePart
from repair_job import RepairJob
from invoice import Invoice
from file_handler import save_data, load_data


customer1 = Customer(1, "Hassan", "0559876543")
customer1.display_customer()

customer1.update_name("Hassan Ali")
customer1.update_phone("0509876543")

print("\nUpdated customer")
customer1.display_customer()


screen = SparePart(1, "iPhone 13 Screen", 275, 7)
battery = SparePart(2, "iPhone 13 Battery", 85, 4)

screen.add_stock(2)

screen.display_part()
battery.display_part()

print("Screen available:", screen.check_availability(1))


job1 = RepairJob(101, customer1, "iPhone 13", "Broken screen")

job1.display_job()
job1.update_status("In Progress")
job1.add_part(screen)

print("\nRepair details")
job1.display_job()

print("Screens remaining:", screen.quantity)

job1.update_status("Completed")


invoice1 = Invoice(1, job1, 65)

invoice1.display_invoice()

invoice1.record_payment(150)
invoice1.display_invoice()

invoice1.record_payment(invoice1.get_balance())
invoice1.display_invoice()

job1.update_status("Collected")
print("Repair status:", job1.status)


# Check how the program handles incorrect information

try:
    customer2 = Customer(2, "Ahmed", "1234")
except ValueError as error:
    print(error)

try:
    screen.use_stock(20)
except ValueError as error:
    print(error)

try:
    invoice1.record_payment(30)
except ValueError as error:
    print(error)

try:
    job1.update_status("Pending")
except ValueError as error:
    print(error)


# Keep test records separate from registered customers

customers = []

details = {
    "customer_id": customer1.customer_id,
    "name": customer1.name,
    "phone": customer1.phone
}

customers.append(details)

save_data("data/test_customers.json", customers)

records = load_data("data/test_customers.json")

print("\nSaved customer details")

for customer in records:
    print(customer["customer_id"])
    print(customer["name"])
    print(customer["phone"])