class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


def water_plant(plant_name: str) -> None:
    if plant_name != plant_name.capitalize():
        raise PlantError(f"Invalid plant name to water: {plant_name}")
    print(f"Watering {plant_name}: [OK]")


def test_watering_system() -> None:
    print("=== Garden Watering System ===")
    print("Testing valid plants")
    print("Opening watering system")
    plants = ["Tomato", "Lettuce", "Carrot"]

    try:
        for p in plants:
            water_plant(p)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    finally:
        print("Closing watering system")

    print("Testing with invalid plants...")
    print("Opening watering system")
    plants = ["Tomato", "lettuce", "carrot"]
    try:
        for p in plants:
            water_plant(p)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    finally:
        print(".. ending tests and returning to main")
        print("Closing watering system")


if __name__ == "__main__":
    test_watering_system()
    print("All custom error types work correctly")
