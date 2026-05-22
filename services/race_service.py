import random
from utils.decorators import log_race

class RaceService:
    """
    Handles race simulation logic.
    """

    weather_conditions = [
        "Sunny",
        "Rainy",
        "Foggy",
        "Windy"
    ]

    @staticmethod
    @log_race
    def simulate_race(cars):
        """
        Simulate a race and return results.
        """

        print("\n🏁 RACE STARTED 🏁")

        weather = random.choice(
            RaceService.weather_conditions
        )

        print(f"Weather Condition: {weather}\n")

        race_results = []

        for car in cars:
            performance = (
                car.calculate_performance()
            )

            if weather == "Rainy":
                performance -= 15

            elif weather == "Foggy":
                performance -= 10

            elif weather == "Windy":
                performance -= 5

            performance += random.randint(-10, 10)

            race_results.append(
                (car, performance)
            )

            print(
                f"{car.brand} "
                f"{car.model} "
                f"final performance: "
                f"{round(performance, 2)}"
            )

        winner = max(
            race_results,
            key=lambda result: result[1]
        )

        print("\n🏆 WINNER:")
        print(
            f"{winner[0].brand} "
            f"{winner[0].model}"
        )

        return {
            "winner": (
                f"{winner[0].brand} "
                f"{winner[0].model}"
            ),
            "weather": weather
        }