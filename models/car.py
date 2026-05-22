class Car:
    """
    Base class for all race cars.
    """

    def __init__(self, brand, model, year, max_speed, mileage):
        self.brand = brand
        self.model = model
        self.year = year
        self.max_speed = max_speed
        self.mileage = mileage

    def calculate_performance(self):
        """
        Calculate general car performance.
        """
        performance = self.max_speed - (self.mileage * 0.01)
        return round(performance, 2)

    def display_info(self):
        """
        Display car information.
        """
        return (
            f"{self.brand} {self.model} "
            f"({self.year}) | "
            f"Speed: {self.max_speed} km/h | "
            f"Mileage: {self.mileage} km"
        )