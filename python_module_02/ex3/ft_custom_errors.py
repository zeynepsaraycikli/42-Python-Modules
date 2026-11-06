from typing import Optional


class GardenError(Exception):
    def __init__(self, message: Optional[str] = None) -> None:
        if message is None:
            message = "Unknown garden error"
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: Optional[str] = None) -> None:
        if message is None:
            message = "Unknown plant error"
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: Optional[str] = None) -> None:
        if message is None:
            message = "Unknown water error"
        super().__init__(message)


def trigger_plant_issue() -> None:
    raise PlantError("The tomato plant is wilting!")


def trigger_water_issue() -> None:
    raise WaterError("Not enough water in the tank!")


def test_custom_errors() -> None:
    print("=== Custom Garden Errors Demo ===")

    print("Testing PlantError...")
    try:
        trigger_plant_issue()
    except PlantError as e:
        print(f"Caught PlantError: {e}")

    print("Testing WaterError...")
    try:
        trigger_water_issue()
    except WaterError as e:
        print(f"Caught WaterError: {e}")

    print("Testing catching all garden errors...")
    for action in [trigger_plant_issue, trigger_water_issue]:
        try:
            action()
        except GardenError as e:
            print(f"Caught GardenError: {e}")

    print("All custom error types work correctly!")


if __name__ == "__main__":
    test_custom_errors()
