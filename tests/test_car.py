import unittest

from models.electric_car import ElectricCar
from models.gas_car import GasCar


class TestCars(unittest.TestCase):

    def test_electric_car_performance(self):

        car = ElectricCar(
            "Tesla",
            "Model S Plaid",
            2024,
            322,
            12000,
            100
        )

        self.assertTrue(
            car.calculate_performance() > 0
        )

    def test_gas_car_performance(self):

        car = GasCar(
            "BMW",
            "M4 Competition",
            2022,
            290,
            40000,
            80
        )

        self.assertTrue(
            car.calculate_performance() > 0
        )


if __name__ == "__main__":
    unittest.main()