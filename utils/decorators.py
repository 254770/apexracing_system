from functools import wraps


def log_race(func):
    """
    Logs race execution.
    """

    @wraps(func)
    def wrapper(*args, **kwargs):

        print("\n[LOG] Starting race simulation...")

        result = func(*args, **kwargs)

        print("[LOG] Race simulation completed.\n")

        return result

    return wrapper