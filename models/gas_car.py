from models.car import Car


class GasCar(Car):
    """
    Gas-powered race car class.
    """

    def __init__(
        self,
        brand,
        model,
        year,
        max_speed,
        mileage,
        fuel_tank
    ):
        super().__init__(
            brand,
            model,
            year,
            max_speed,
            mileage
        )

        self.fuel_tank = fuel_tank

    def calculate_performance(self):

        return (
            self.max_speed
            + self.fuel_tank
            - (self.mileage / 1000)
        )

    def display_info(self):
        return (
            f"⛽ {self.brand} {self.model} "
            f"({self.year}) | "
            f"Fuel Tank: {self.fuel_tank} L"
        )