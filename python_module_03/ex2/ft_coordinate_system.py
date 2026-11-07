import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        try:
            user_input = input(
                "Enter new coordinates as floats in format 'x,y,z': "
            )
            parts = user_input.split(",")
            if len(parts) != 3:
                print("Invalid syntax")
                continue

            cleaned_parts = [p.strip() for p in parts]
            parsed_coords: list[float] = []
            valid = True

            for p in cleaned_parts:
                try:
                    parsed_coords.append(float(p))
                except ValueError as ve:
                    print(f"Error on parameter '{p}': {ve}")
                    valid = False
                    break

            if not valid:
                continue

            return (parsed_coords[0], parsed_coords[1], parsed_coords[2])

        except (KeyboardInterrupt, EOFError):
            print("\nInput cancelled.")
            return (0.0, 0.0, 0.0)


def calculate_distance(
    pos1: tuple[float, float, float],
    pos2: tuple[float, float, float],
) -> float:
    return math.sqrt(
        (pos2[0] - pos1[0]) ** 2
        + (pos2[1] - pos1[1]) ** 2
        + (pos2[2] - pos1[2]) ** 2
    )


def coordinate_system() -> None:
    print("=== Game Coordinate System ===")

    print("Get a first set of coordinates")
    pos1 = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")

    dist_center = calculate_distance((0.0, 0.0, 0.0), pos1)
    print(f"Distance to center: {round(dist_center, 4)}")

    print("Get a second set of coordinates")
    pos2 = get_player_pos()
    dist_between = calculate_distance(pos1, pos2)
    dist_str = round(dist_between, 4)
    print(f"Distance between the 2 sets of coordinates: {dist_str}")


if __name__ == "__main__":
    coordinate_system()
