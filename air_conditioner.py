from appliance import Appliance

class AirConditioner(Appliance):

    def __init__(self, name, power_watts, hours_used, cost_per_kwh):
        super().__init__(
            name, power_watts, hours_used, cost_per_kwh
        )

    # Change the parent energy calculation

    def calculate_energy_kwh(self):
        return (
            self.get_power_watts()
            * self.get_hours_used()
        ) / 1000
