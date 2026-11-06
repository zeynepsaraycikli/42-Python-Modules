from typing import List, Optional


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


def water_plant(plant_name: str) -> None:
    if plant_name != str.capitalize(plant_name):
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")
    print(f"Watering {plant_name}: [OK]")


def test_watering_system(plants: List[str]) -> None:
    print("Opening watering system")
    try:
        for plant in plants:
            water_plant(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")


def main() -> None:
    print("=== Garden Watering System ===")

    print("Testing valid plants...")
    valid_plants = ["Tomato", "Lettuce", "Carrots"]
    test_watering_system(valid_plants)

    print("Testing invalid plants...")
    invalid_plants = ["Tomato", "lettuce"]
    test_watering_system(invalid_plants)

    print("Cleanup always happens, even with errors!")


if __name__ == "__main__":
    main()
