class Plant:
    def __init__(self, name: str, height: float, age_day: int) -> None:
        self.name = name
        self.height = height
        self.age_day = age_day

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age_day} days old")

    def grow(self) -> None:
        self.height += 0.8

    def age(self) -> None:
        self.age_day += 1


def ft_plant_growth() -> None:
    rose = Plant("Rose", 25.0, 30)
    print("=== Garden Plant Growth ===")
    rose.show()

    first = rose.height
    for i in range(1, 8):
        rose.grow()
        rose.age()
        print(f"=== Day {i} ===")
        rose.show()

    last = rose.height
    total_growth = round(last - first, 1)
    print(f"Growth this week: {total_growth}cm")


if __name__ == "__main__":
    ft_plant_growth()
