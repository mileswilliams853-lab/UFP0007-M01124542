from appliance import Appliance

class Fridge(Appliance):

    def __init__(self, name, power_watts, hours_used,
                 cost_per_kwh, compressor_factor):

        super().__init__(
            name, power_watts, hours_used, cost_per_kwh
        )

        self.set_compressor_factor(compressor_factor)

    def get_compressor_factor(self):
        return self.__compressor_factor

    def set_compressor_factor(self, factor):
        if isinstance(factor, bool) or not isinstance(factor, (int, float)):
            raise ValueError("Compressor factor must be a number.")

        if factor <= 0 or factor > 1:
            raise ValueError("Compressor factor must be between 0 and 1.")

        self.__compressor_factor = float(factor)

    # Parent energy calculation

    def calculate_energy_kwh(self):
        return (
            super().calculate_energy_kwh()
            * self.__compressor_factor
        )