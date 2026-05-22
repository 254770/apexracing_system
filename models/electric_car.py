from models.car import Car


class ElectricCar(Car):
    """
    Electric race car class.
    """

    def __init__(
        self,
        brand,
        model,
        year,
        max_speed,
        mileage,
        battery_capacity
    ):
        super().__init__(
            brand,
            model,
            year,
            max_speed,
            mileage
        )

        self.battery_capacity = battery_capacity

    def calculate_performance(self):
        """
        Override performance calculation.
        """
        performance = (
            self.max_speed
            + (self.battery_capacity * 0.2)
            - (self.mileage * 0.005)
        )

        return round(performance, 2)

    def display_info(self):
        return (
            f"⚡ {self.brand} {self.model} "
            f"({self.year}) | "
            f"Battery: {self.battery_capacity} kWh"
        )