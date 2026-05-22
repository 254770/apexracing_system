import csv
import json


class FileService:
    """
    Handles file operations.
    """

    @staticmethod
    def save_cars_to_csv(cars, filename):
        """
        Save cars to CSV file.
        """

        with open(
            filename,
            mode="w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Brand",
                "Model",
                "Year",
                "Max Speed",
                "Mileage"
            ])

            for car in cars:
                writer.writerow([
                    car.brand,
                    car.model,
                    car.year,
                    car.max_speed,
                    car.mileage
                ])

        print(f"\n✅ Cars saved to {filename}")

    @staticmethod
    def save_race_history(
        winner,
        weather,
        filename
    ):
        """
        Save race history to JSON.
        """

        race_data = {
            "winner": winner,
            "weather": weather
        }

        try:
            with open(
                filename,
                "r",
                encoding="utf-8"
            ) as file:

                history = json.load(file)

        except (
            FileNotFoundError,
            json.JSONDecodeError
        ):
            history = []

        history.append(race_data)

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                history,
                file,
                indent=4
            )

        print(
            f"✅ Race history saved to {filename}"
        )