import time


def race_progress_generator(car_name):
    """
    Simulates race progress lap-by-lap.
    """

    for lap in range(1, 6):

        time.sleep(0.5)

        yield (
            f"{car_name} completed "
            f"lap {lap}"
        )