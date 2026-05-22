import re


def validate_car_brand(brand):
    """
    Validate car brand.
    """

    pattern = r"^[A-Za-z0-9 ]{2,20}$"

    return re.match(pattern, brand)


def validate_car_year(year):
    """
    Validate car year.
    """

    pattern = r"^(19|20)\d{2}$"

    return re.match(pattern, str(year))