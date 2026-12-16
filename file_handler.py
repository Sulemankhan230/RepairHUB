##Save and load RepairHUB data

import json


def save_data(filename, records):
    """Save a list of records to a file."""

    with open(filename, "w") as file:
        data = json.dumps(records)
        file.write(data)


def load_data(filename):
    """Read saved records from a file."""

    try:
        with open(filename, "r") as file:
            data = file.read()

        # An empty file has no records to load
        if data == "":
            return []

        records = json.loads(data)
        return records

    except FileNotFoundError:
        print("File not found:", filename)
        return []