
from storage import save_appliances

class EnergyMonitor:
    def __init__(self, appliances=None):
        self.appliances = appliances if appliances is not None else []

    # Add an appliance
    def add_appliance(self, appliance):
        self.appliances.append(appliance)

    # View all appliances
    def view_appliances(self):
        return self.appliances

    # Search for an appliance by name
    def search_appliance(self, name):

        for appliance in self.appliances:
            if appliance.get_name().lower() == name.strip().lower():
                return appliance
        return None

    # Update an existing appliance
    def update_appliance(self, name, power, hours, cost):
        appliance = self.search_appliance(name)
        if appliance is None:
            return False
        appliance.set_power_watts(power)
        appliance.set_hours_used(hours)
        appliance.set_cost_per_kwh(cost)
        return True

    # Save appliance information
    def save_data(self):
        save_appliances(self.appliances)

            