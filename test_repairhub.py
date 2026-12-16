"""Tests for RepairHUB."""

import os
import unittest
from tempfile import TemporaryDirectory
from unittest.mock import patch

from customer import Customer
from file_handler import load_data, save_data
from invoice import Invoice
from main import update_repair_status
from repair_job import RepairJob
from spare_part import SparePart


class RepairTests(unittest.TestCase):
    def setUp(self):
        self.customer = Customer(1, "Test Customer", "0000000000")
        self.job = RepairJob(101, self.customer, "iPhone 13", "Broken screen")
        self.screen = SparePart(1, "iPhone 13 Screen", 275, 7)

    def test_customer_updates(self):
        self.customer.update_name("Updated Customer")
        self.customer.update_phone("0000000001")
        self.assertEqual(self.customer.name, "Updated Customer")
        self.assertEqual(self.customer.phone, "0000000001")

        with self.assertRaises(ValueError):
            self.customer.update_phone("1234")
        self.assertEqual(self.customer.phone, "0000000001")

    def test_stock(self):
        self.screen.add_stock(2)
        self.assertEqual(self.screen.quantity, 9)
        self.assertTrue(self.screen.check_availability(9))
        self.assertFalse(self.screen.check_availability(10))
        with self.assertRaises(ValueError):
            self.screen.use_stock(20)
        self.assertEqual(self.screen.quantity, 9)

    def test_assign_part(self):
        with self.assertRaises(ValueError):
            self.job.add_part(self.screen)
        self.assertEqual(self.screen.quantity, 7)
        self.assertEqual(self.job.parts_used, [])

        self.job.update_status("In Progress")
        self.job.add_part(self.screen)
        self.assertEqual(self.screen.quantity, 6)
        self.assertEqual(self.job.calculate_parts_cost(), 275)

    def test_invoice_payments(self):
        self.job.update_status("In Progress")
        self.job.add_part(self.screen)
        self.job.update_status("Completed")
        bill = Invoice(1, self.job, 65)
        self.assertEqual(bill.calculate_total(), 340)
        bill.record_payment(150)
        self.assertEqual(bill.get_balance(), 190)

        with self.assertRaises(ValueError):
            bill.record_payment(191)
        self.assertEqual(bill.amount_paid, 150)
        bill.record_payment(190)
        self.assertEqual(bill.get_balance(), 0)

    def test_invalid_status(self):
        with self.assertRaises(ValueError):
            self.job.update_status("Collected")
        self.assertEqual(self.job.status, "Pending")

    def test_collection_requires_full_payment(self):
        customers = [vars(self.customer)]
        repair = {"job_id": 101, "customer_id": 1, "device": "iPhone 13",
                  "problem": "Broken screen", "status": "Completed",
                  "parts_used": []}
        invoice = {"invoice_id": 1, "job_id": 101, "parts_cost": 0,
                   "labour_cost": 80, "amount_paid": 30}

        # Repeat collection with no invoice, partial payment and full payment.
        with patch("builtins.input", side_effect=["101", "3"] * 3), \
                patch("main.save_data") as save:
            update_repair_status(customers, [repair], [])
            self.assertEqual(repair["status"], "Completed")
            update_repair_status(customers, [repair], [invoice])
            self.assertEqual(repair["status"], "Completed")
            save.assert_not_called()

            invoice["amount_paid"] = 80
            update_repair_status(customers, [repair], [invoice])
            self.assertEqual(repair["status"], "Collected")
            save.assert_called_once_with("data/repairs.json", [repair])

    def test_customer_file(self):
        records = [vars(self.customer)]
        with TemporaryDirectory() as folder:
            filename = os.path.join(folder, "customers.json")
            save_data(filename, records)
            self.assertEqual(load_data(filename), records)
            with open(filename, "w") as file:
                file.write("[")
            with self.assertRaisesRegex(ValueError, "Invalid JSON"):
                load_data(filename)


if __name__ == "__main__":
    unittest.main()
