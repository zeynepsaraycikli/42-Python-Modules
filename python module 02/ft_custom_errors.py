class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def plant_error() -> None:
    raise PlantError("The tomato is wilting")


def water_error() -> None:
    raise WaterError("Not enoughh water in the tank!!\n")


def ft_custom_errors() -> None:
    print("Testing PlantError...")

    try:
        plant_error()
    except PlantError as p:
        print(f"Caught PlantError: {p}")

    print("Testing WaterError ..")

    try:
        water_error()
    except WaterError as w:
        print(f"Caught WaterError: {w}")
    print("Testing cathcing all garden errors...")

    try:
        plant_error()
    except GardenError as g:
        print(f"Caught GardenError: {g}")

    try:
        water_error()
    except GardenError as g:
        print(f"Caught GardenError: {g}")


if __name__ == "__main__":
    print("=== Garden Watering Demo ===")
    ft_custom_errors()
    print("All custom error types work correctly")
