
import json
from pathlib import Path

FILE = Path(__file__).with_name("disasters.json")


def load_disasters():
    if FILE.exists():
        with open(FILE, "r") as f:
            return json.load(f)
    return []


def save_disasters(disasters):
    with open(FILE, "w") as f:
        json.dump(disasters, f, indent=4)


def add_disaster():
    disasters = load_disasters()

    name = input("Enter disaster name/type: ").strip()
    location = input("Enter disaster location: ").strip()

    if not name or not location:
        print("Name and location cannot be empty.")
        return

    print("\nSeverity Levels:")
    print("1. Low")
    print("2. Medium")
    print("3. High")
    print("4. Critical")

    severity_choice = input("Select severity: ")

    severity = {
        "1": "Low",
        "2": "Medium",
        "3": "High",
        "4": "Critical"
    }

    if severity_choice not in severity:
        print("Invalid severity!")
        return

    disaster = {
        "id": max([d["id"] for d in disasters], default=0) + 1,
        "name": name,
        "location": location,
        "severity": severity[severity_choice],
        "status": "Active"
    }

    disasters.append(disaster)
    save_disasters(disasters)

    print("Disaster registered successfully!")


def view_disasters():
    disasters = load_disasters()

    print("\n===== DISASTER DETAILS =====")

    if not disasters:
        print("No disasters registered.")
        return

    for d in disasters:
        print(
            f'ID: {d["id"]} | Type: {d["name"]} | '
            f'Location: {d["location"]} | '
            f'Severity: {d["severity"]} | Status: {d["status"]}'
        )


def update_disaster_status():
    disasters = load_disasters()
    view_disasters()

    try:
        disaster_id = int(input("Enter disaster ID: "))

        for d in disasters:
            if d["id"] == disaster_id:
                print("1. Active")
                print("2. Resolved")

                choice = input("Select status: ")

                if choice == "1":
                    d["status"] = "Active"
                elif choice == "2":
                    d["status"] = "Resolved"
                else:
                    print("Invalid choice!")
                    return

                save_disasters(disasters)
                print("Disaster status updated!")
                return

        print("Disaster not found.")

    except ValueError:
        print("Enter a valid ID.")


def disaster_menu():
    while True:
        print("\n===== DISASTER MANAGEMENT =====")
        print("1. Register Disaster")
        print("2. View Disasters")
        print("3. Update Disaster Status")
        print("4. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            add_disaster()
        elif choice == "2":
            view_disasters()
        elif choice == "3":
            update_disaster_status()
        elif choice == "4":
            break
        else:
            print("Invalid choice!")
