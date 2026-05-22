print("PROGRAM STARTED")

from models.electric_car import ElectricCar
from models.gas_car import GasCar

from services.race_service import RaceService
from services.file_service import FileService

from utils.generators import race_progress_generator

from utils.validators import (
    validate_car_brand,
    validate_car_year
)


car1 = ElectricCar(
    "Tesla",
    "Model S Plaid",
    2024,
    322,
    12000,
    100
)

car2 = GasCar(
    "BMW",
    "M4 Competition",
    2022,
    300,
    5000,
    80
)

cars = [car1, car2]

leaderboard = {}


while True:

    print("\n🏎️ APEX RACING SYSTEM")
    print("1. Show Cars")
    print("2. Start Race")
    print("3. Save Cars")
    print("4. Validation Test")
    print("5. Show Leaderboard")
    print("6. Exit")

    choice = input("\nChoose option: ")

    if choice == "1":

        print("\n🚗 AVAILABLE CARS:\n")

        for car in cars:

            print(car.display_info())

            print(
                "Performance:",
                car.calculate_performance()
            )

            print("-" * 40)

    elif choice == "2":

        race_result = (
            RaceService.simulate_race(cars)
        )

        winner_name = race_result["winner"]

        if winner_name in leaderboard:
            leaderboard[winner_name] += 1
        else:
            leaderboard[winner_name] = 1

        FileService.save_race_history(
            race_result["winner"],
            race_result["weather"],
            "data/race_history.json"
        )

        print("\n🏎️ RACE PROGRESS:\n")

        for update in race_progress_generator(
            race_result["winner"]
        ):

            print(update)

    elif choice == "3":

        FileService.save_cars_to_csv(
            cars,
            "data/cars.csv"
        )

    elif choice == "4":

        print("\n🔍 VALIDATION TESTS\n")

        print(
            "Tesla valid:",
            bool(validate_car_brand("Tesla"))
        )

        print(
            "Year valid:",
            bool(validate_car_year(2024))
        )

    elif choice == "5":

        print("\n🏆 LEADERBOARD\n")

        if leaderboard:

            sorted_leaderboard = sorted(
                leaderboard.items(),
                key=lambda item: item[1],
                reverse=True
            )

            for driver, wins in sorted_leaderboard:

                print(
                    f"{driver}: {wins} wins"
                )

        else:

            print("No races completed yet.")

    elif choice == "6":

        print("\n👋 Exiting system...")
        break

    else:

        print("\n❌ Invalid option.")