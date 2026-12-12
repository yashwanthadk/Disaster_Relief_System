
from resource_management import (
    resource_menu,
    load_resources
)

from disaster_management import (
    disaster_menu,
    load_disasters
)

from victim_management import (
    victim_menu,
    load_victims
)

from relief_distribution import (
    distribution_menu,
    load_distributions
)


def dashboard():
    resources = load_resources()
    disasters = load_disasters()
    victims = load_victims()
    distributions = load_distributions()

    total_resources = sum(r["quantity"] for r in resources)
    total_people = sum(v["people"] for v in victims)
    active_disasters = sum(
        1 for d in disasters if d["status"] == "Active"
    )
    total_distributed = sum(
        r["quantity"] for r in distributions
    )

    print("\n========== PROJECT DASHBOARD ==========")
    print("Total Resource Types:", len(resources))
    print("Total Available Resources:", total_resources)
    print("Total Registered Disasters:", len(disasters))
    print("Active Disasters:", active_disasters)
    print("Total Registered Victims:", len(victims))
    print("Total Affected People:", total_people)
    print("Total Resources Distributed:", total_distributed)
    print("=======================================")


def main():
    while True:
        print("\n")
        print("=" * 48)
        print("       DISASTER RELIEF RESOURCE")
        print("          MANAGEMENT SYSTEM")
        print("=" * 48)

        print("1. Resource Management")
        print("2. Disaster Management")
        print("3. Victim Management")
        print("4. Relief Distribution")
        print("5. Project Dashboard")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            resource_menu()

        elif choice == "2":
            disaster_menu()

        elif choice == "3":
            victim_menu()

        elif choice == "4":
            distribution_menu()

        elif choice == "5":
            dashboard()

        elif choice == "6":
            print("\nThank you for using Disaster Relief System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
