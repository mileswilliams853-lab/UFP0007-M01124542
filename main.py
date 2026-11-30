from appliance import Appliance
from fridge import Fridge
from air_conditioner import AirConditioner
from energy_monitor import EnergyMonitor
from storage import load_appliances

# Get collected number input
def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input. Please enter a number.")

#  Get appliance information
def get_appliance_details():
    while True:
        name = input("Enter appliance name: ").strip()
        if name:
            break
        print("Name cannot be empty.")
    while True:
        power = get_number("Enter power in watts: ")
        if power > 0:
            break
        print("Power must be greater than zero.")
    while True:
        hours = get_number("Enter hours used per day: ")
        if 0 <= hours <= 24:
            break
        print("Hours must be between 0 and 24.")
    while True:
        cost = get_number("Enter electricity cost per kWh: ")
        if cost >= 0:
            break
        print("Cost cannot be negative.")
    return name, power, hours, cost

# Add a new appliance
def add_appliance(monitor):
    print("\n1. Fridge")
    print("2. Air Conditioner")
    choice = input("Select appliance type: ")
    if choice not in ("1", "2"):
        print("Invalid appliance type.")
        return
    try:
        name, power, hours, cost = get_appliance_details()
        if choice == "1":
            while True:
                factor = get_number(
                    "Enter compressor factor (0 to 1): "
                )
                if 0 < factor <= 1:
                    break
                print("Factor must be greater than 0 and at most 1.")
            appliance = Fridge(
                name, power, hours, cost, factor
            )
        else:
            appliance = AirConditioner(
                name, power, hours, cost
            )
        monitor.add_appliance(appliance)
        print("Appliance added successfully!")
    except ValueError as error:
        print("Error:", error)


# View all appliances
def view_appliances(monitor):
    appliances = monitor.view_appliances()
    if not appliances:
        print("No appliances found.")
        return
    for appliance in appliances:
        print("\n------------------------------")
        print("Name:", appliance.get_name())
        print("Power:", appliance.get_power_watts(), "W")
        print("Hours:", appliance.get_hours_used())
        print("Energy:",
              f"{appliance.calculate_energy_kwh():.2f} kWh")
        print("Cost:",
              f"Rs {appliance.calculate_cost():.2f}")

# Update allappliance details
def update_appliance(monitor):
    name = input("Enter appliance name to update: ")
    appliance = monitor.search_appliance(name)
    if appliance is None:
        print("Appliance not found.")
        return
    print("Enter the new information:")
    try:
        _, power, hours, cost = get_appliance_details()

        # Keep the original names
        success = monitor.update_appliance(
            name, power, hours, cost
        )
        if success and isinstance(appliance, Fridge):
            while True:
                factor = get_number(
                    "Enter new compressor factor: "
                )
                if 0 < factor <= 1:
                    appliance.set_compressor_factor(factor)
                    break
                print("Factor must be greater than 0 and at most 1.")
        if success:
            print("Appliance updated successfully!")
    except ValueError as error:
        print("Error:", error)

# Search for an appliance
def search_appliance(monitor):
    name = input("Enter appliance name to search: ")
    appliance = monitor.search_appliance(name)
    if appliance is None:
        print("Appliance not found.")
    else:
        print("\nAppliance found!")
        print("Name:", appliance.get_name())
        print("Energy:",
              f"{appliance.calculate_energy_kwh():.2f} kWh")
        print("Cost:",
              f"Rs {appliance.calculate_cost():.2f}")

# Display total energy and cost
def display_summary(monitor):
    total_energy = 0
    total_cost = 0
    for appliance in monitor.view_appliances():
        total_energy += appliance.calculate_energy_kwh()
        total_cost += appliance.calculate_cost()
    print("\n========== TOTAL SUMMARY ==========")
    print(f"Total Energy: {total_energy:.2f} kWh")
    print(f"Total Cost: Rs {total_cost:.2f}")
    print("===================================")

# Main program
def main():
    appliances = load_appliances()

    # Create default appliances if no saved data exists
    if not appliances:
        appliances = [
            Fridge("Samsung Fridge", 150, 24, 10, 0.4),
            AirConditioner("LG Air Conditioner", 1500, 5, 10)
        ]
    monitor = EnergyMonitor(appliances)
    print("=" * 40)
    print("       HOME ENERGY MONITOR")
    print("=" * 40)

    # Keep display menu until the user exits
    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Add Appliance")
        print("2. View Appliances")
        print("3. Update Appliance")
        print("4. Search Appliance")
        print("5. View Energy Summary")
        print("6. Exit")
        print("===============================")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_appliance(monitor)
        elif choice == "2":
            view_appliances(monitor)
        elif choice == "3":
            update_appliance(monitor)
        elif choice == "4":
            search_appliance(monitor)
        elif choice == "5":
            display_summary(monitor)
        elif choice == "6":
            monitor.save_data()
            print("Appliance information saved.")
            print("Thank you for using Home Energy Monitor!")
            break
        else:
            print("Invalid choice. Please select 1 to 6.")

if __name__ == "__main__":
    main()