import csv
FILENAME = "appliances.csv"

def save_appliances(appliances):
    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Type",
            "Name",
            "Power Watts",
            "Hours Used",
            "Cost Per kWh",
            "Compressor Factor"
        ])

        for appliance in appliances:
            if appliance.__class__.__name__ == "Fridge":
                appliance_type = "Fridge"
                factor = appliance.get_compressor_factor()
            else:
                appliance_type = "AirConditioner"
                factor = ""
            writer.writerow([
                appliance_type,
                appliance.get_name(),
                appliance.get_power_watts(),
                appliance.get_hours_used(),
                appliance.get_cost_per_kwh(),
                factor
            ])

def load_appliances():
    from fridge import Fridge
    from air_conditioner import AirConditioner

    appliances = []
    try:
        with open(FILENAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    if row["Type"] == "Fridge":
                        appliance = Fridge(
                            row["Name"],
                            float(row["Power Watts"]),
                            float(row["Hours Used"]),
                            float(row["Cost Per kWh"]),
                            float(row["Compressor Factor"])
                        )
                    elif row["Type"] == "AirConditioner":
                        appliance = AirConditioner(
                            row["Name"],
                            float(row["Power Watts"]),
                            float(row["Hours Used"]),
                            float(row["Cost Per kWh"])
                        )
                    else:
                        continue
                    appliances.append(appliance)
                except (ValueError, KeyError):
                    continue
    except FileNotFoundError:
        return []

    return appliances

