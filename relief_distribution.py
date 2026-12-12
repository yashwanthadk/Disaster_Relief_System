
import json
from pathlib import Path
from datetime import datetime

from resource_management import (
    get_resource,
    deduct_resource
)

FILE = Path(__file__).with_name("distributions.json")


def load_distributions():
    if FILE.exists():
        with open(FILE, "r") as f:
            return json.load(f)
    return []


def save_distributions(records):
    with open(FILE, "w") as f:
        json.dump(records, f, indent=4)


def distribute_resource():
    print("\n===== RELIEF RESOURCE DISTRIBUTION =====")

    location = input("Enter distribution location: ").strip()
    resource_name = input("Enter resource name: ").strip()

    if not location or not resource_name:
        print("Location and resource name are required.")
        return

    resource = get_resource(resource_name)

    if resource is None:
        print("Resource not found!")
        return

    print("Available quantity:", resource["quantity"])

    try:
        quantity = int(input("Enter quantity to distribute: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        if not deduct_resource(resource_name, quantity):
            print("Insufficient stock!")
            return

    except ValueError:
        print("Enter a valid quantity.")
        return

    records = load_distributions()

    record = {
        "id": max([r["id"] for r in records], default=0) + 1,
        "location": location,
        "resource": resource_name,
        "quantity": quantity,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    records.append(record)
    save_distributions(records)

    print("Relief distributed successfully!")


def view_distribution_history():
    records = load_distributions()

    print("\n===== DISTRIBUTION HISTORY =====")

    if not records:
        print("No distribution records found.")
        return

    for r in records:
        print(
            f'ID: {r["id"]} | Location: {r["location"]} | '
            f'Resource: {r["resource"]} | '
            f'Quantity: {r["quantity"]} | Date: {r["date"]}'
        )


def distribution_menu():
    while True:
        print("\n===== RELIEF DISTRIBUTION MENU =====")
        print("1. Distribute Resources")
        print("2. View Distribution History")
        print("3. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            distribute_resource()
        elif choice == "2":
            view_distribution_history()
        elif choice == "3":
            break
        else:
            print("Invalid choice!")
