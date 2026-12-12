
import json
from pathlib import Path

FILE = Path(__file__).with_name("victims.json")


def load_victims():
    if FILE.exists():
        with open(FILE, "r") as f:
            return json.load(f)
    return []


def save_victims(victims):
    with open(FILE, "w") as f:
        json.dump(victims, f, indent=4)


def register_victim():
    victims = load_victims()

    name = input("Enter victim name: ").strip()
    location = input("Enter victim location: ").strip()
    contact = input("Enter contact number: ").strip()

    if not name or not location or not contact:
        print("All fields are required.")
        return

    try:
        people = int(input("Enter number of affected family members: "))
        if people <= 0:
            print("Number must be greater than zero.")
            return
    except ValueError:
        print("Enter a valid number.")
        return

    victim = {
        "id": max([v["id"] for v in victims], default=0) + 1,
        "name": name,
        "location": location,
        "contact": contact,
        "people": people,
        "shelter_required": "Yes"
    }

    victims.append(victim)
    save_victims(victims)

    print("Victim registered successfully!")


def view_victims():
    victims = load_victims()

    print("\n===== VICTIM INFORMATION =====")

    if not victims:
        print("No victim records found.")
        return

    for v in victims:
        print(
            f'ID: {v["id"]} | Name: {v["name"]} | '
            f'Location: {v["location"]} | '
            f'Contact: {v["contact"]} | '
            f'People: {v["people"]} | '
            f'Shelter Required: {v["shelter_required"]}'
        )


def update_victim():
    victims = load_victims()
    view_victims()

    try:
        victim_id = int(input("Enter victim ID to update: "))

        for v in victims:
            if v["id"] == victim_id:
                print("1. Update contact")
                print("2. Update location")
                print("3. Update affected people count")

                choice = input("Enter choice: ")

                if choice == "1":
                    contact = input("Enter new contact: ").strip()
                    if not contact:
                        print("Contact cannot be empty.")
                        return
                    v["contact"] = contact

                elif choice == "2":
                    location = input("Enter new location: ").strip()
                    if not location:
                        print("Location cannot be empty.")
                        return
                    v["location"] = location

                elif choice == "3":
                    try:
                        people = int(input("Enter new people count: "))
                        if people <= 0:
                            print("Count must be positive.")
                            return
                        v["people"] = people
                    except ValueError:
                        print("Invalid number.")
                        return

                else:
                    print("Invalid choice!")
                    return

                save_victims(victims)
                print("Victim details updated!")
                return

        print("Victim not found.")

    except ValueError:
        print("Enter a valid ID.")


def victim_menu():
    while True:
        print("\n===== VICTIM MANAGEMENT =====")
        print("1. Register Victim")
        print("2. View Victims")
        print("3. Update Victim")
        print("4. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            register_victim()
        elif choice == "2":
            view_victims()
        elif choice == "3":
            update_victim()
        elif choice == "4":
            break
        else:
            print("Invalid choice!")
