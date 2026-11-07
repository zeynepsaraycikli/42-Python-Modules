class GardenError(Exception):
    def __init__(self, message: str) -> None:
        self.message = str(message)
        if message is None:
            message = "Unknown garden error"
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str) -> None:
        if message is None:
            message = "Unknown plant error"
        super().__init__(message)


def water_plant(plant_name: str) -> None:
    if plant_name != plant_name.capitalize():
        raise PlantError(f"Invalid plant name to water: {plant_name}")
    print(f"Watering {plant_name}: [OK]")


def watering() -> None:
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
        print("Closing watering system")
        print(".. ending tests and returning to main")

    print("Testing with invalid plants...")


if __name__ == "__main__":
    watering()
    print("All custom error types work correctly")
