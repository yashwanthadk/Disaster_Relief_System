
import json
from pathlib import Path

FILE = Path(__file__).with_name("resources.json")


def load_resources():
    if FILE.exists():
        with open(FILE, "r") as f:
            return json.load(f)
    return []


def save_resources(resources):
    with open(FILE, "w") as f:
        json.dump(resources, f, indent=4)


def add_resource():
    resources = load_resources()

    name = input("Enter resource name: ").strip()
    if not name:
        print("Resource name cannot be empty.")
        return

    try:
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return
    except ValueError:
        print("Enter a valid number.")
        return

    resource = next(
        (r for r in resources if r["name"].lower() == name.lower()),
        None
    )

    if resource:
        resource["quantity"] += quantity
    else:
        resources.append({
            "id": max([r["id"] for r in resources], default=0) + 1,
            "name": name,
            "quantity": quantity
        })

    save_resources(resources)
    print("Resource added successfully!")


def view_resources():
    resources = load_resources()

    print("\n----- AVAILABLE RESOURCES -----")
    if not resources:
        print("No resources available.")
        return

    for r in resources:
        print(f'ID: {r["id"]} | Name: {r["name"]} | Quantity: {r["quantity"]}')


def update_resource():
    resources = load_resources()
    view_resources()

    try:
        resource_id = int(input("Enter resource ID to update: "))
        quantity = int(input("Enter new quantity: "))

        if quantity < 0:
            print("Quantity cannot be negative.")
            return

        for r in resources:
            if r["id"] == resource_id:
                r["quantity"] = quantity
                save_resources(resources)
                print("Resource updated successfully!")
                return

        print("Resource ID not found.")

    except ValueError:
        print("Enter valid numbers.")


def delete_resource():
    resources = load_resources()
    view_resources()

    try:
        resource_id = int(input("Enter resource ID to delete: "))

        updated = [r for r in resources if r["id"] != resource_id]

        if len(updated) == len(resources):
            print("Resource ID not found.")
        else:
            save_resources(updated)
            print("Resource deleted successfully!")

    except ValueError:
        print("Invalid ID.")


def get_resource(name):
    resources = load_resources()
    return next(
        (r for r in resources if r["name"].lower() == name.lower()),
        None
    )


def deduct_resource(name, quantity):
    resources = load_resources()

    for r in resources:
        if r["name"].lower() == name.lower():
            if quantity <= 0 or r["quantity"] < quantity:
                return False

            r["quantity"] -= quantity
            save_resources(resources)
            return True

    return False


def resource_menu():
    while True:
        print("\n===== RESOURCE MANAGEMENT =====")
        print("1. Add Resource")
        print("2. View Resources")
        print("3. Update Resource")
        print("4. Delete Resource")
        print("5. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            add_resource()
        elif choice == "2":
            view_resources()
        elif choice == "3":
            update_resource()
        elif choice == "4":
            delete_resource()
        elif choice == "5":
            break
        else:
            print("Invalid choice!")
