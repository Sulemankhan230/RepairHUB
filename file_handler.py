"""Save and load RepairHUB records."""

import json


def save_data(filename, records):
    """Save the records as JSON."""

    data = json.dumps(records)

    with open(filename, "w") as file:
        file.write(data)


def load_data(filename):
    """Read a list of records from a JSON file."""

    try:
        with open(filename, "r") as file:
            data = file.read()

        records = json.loads(data)

    except ValueError:
        raise ValueError("Invalid JSON in " + filename)

    # Each file should contain a list of records
    if type(records) != list:
        raise ValueError("Expected a list in " + filename)

    return records