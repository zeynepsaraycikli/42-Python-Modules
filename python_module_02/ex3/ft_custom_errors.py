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


class WaterError(GardenError):
    def __init__(self, message: str):
        if message is None:
            message = "Unknown water error"
        super().__init__(message)


def ft_custom_errors() -> None:
    print("Testing PlantError...")
    try:
        raise PlantError("The tomato is wilting\n")
    except PlantError as p:
        print(f"Caught PlantError: {p}")

    print("Testing WaterError ..")
    try:
        raise WaterError("Not enoughh water in the tank!!\n")
    except WaterError as w:
        print(f"Caught WaterError: {w}")
    print("Testing cathcing all garden errors...")
    try:
        raise GardenError("The tomato is wilting")
    except GardenError as g:
        print(f"Caught GardenError: {g}")
    try:
        raise GardenError("Not enoughh water in the tank!!\n")
    except GardenError as g:
        print(f"Caught GardenError: {g}")


if __name__ == "__main__":
    print("=== Garden Watering System ===")
    ft_custom_errors()
    print("All custom error types work correctly")
