# RepairHUB

RepairHUB is my university project for the B100 Python Programming
module at GISMA University of Applied Sciences.

I developed this program to help a small mobile phone repair shop
manage its daily activities.

## Features

- Register customers
- Manage spare parts and stock
- Create and update repair jobs
- Generate invoices and record payments
- Save customer and repair information using JSON files

## How to Run

Install Python 3.12, download the project and open the project
folder in VS Code.

Run the following command in the terminal.

```bash
python main.py
```

No additional packages are required.

## Example Usage

The sample customer is fictional. To try a screen repair with the
included data, use customer 1 and spare part 1.

1. Create a repair job (option 6) with an unused ID, such as 103.
2. Update the job to **In Progress** (option 8) before assigning a part.
3. Assign the screen (option 9). Stock drops by one.
4. Change the job to **Completed** (option 8).
5. Create an invoice (option 10) with an unused ID and 50 SAR for labour.
   With the 250 SAR screen, the total is 300 SAR.
6. Record payments (option 12) until the balance is zero, then mark
   the job **Collected** (option 8).

Each repair can have zero or one invoice. This prevents duplicate
billing. The invoice keeps the original parts cost so later price
changes do not affect an existing bill.

## Tests

Run `python -m unittest -v` from the project folder.
The tests use temporary files or simulated menu input and leave the
sample data unchanged. For example, they check that a repair stays
Completed when 50 SAR is still owed and can be collected after payment.

## Project Files

- main.py – Main menu
- customer.py – Customer information
- spare_part.py – Spare parts and stock
- repair_job.py – Repair jobs
- invoice.py – Invoices and payments
- file_handler.py – Saving and loading data
- test_repairhub.py – Testing
- data/ – JSON files containing saved records

## Author

Suleman Khan
