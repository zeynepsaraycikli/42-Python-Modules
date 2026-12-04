class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self._age_days = 0

        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height set to default value (0.0)")
        else:
            self._height = height
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age set to default value (0)")
        else:
            self._age_days = age

    def grow(self, amount: float) -> None:
        self._height += amount

    def age(self, days: int) -> None:
        self._age_days += days

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age_days

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {height:g}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age_days = age
            print(f"Age updated: {age} days")


def ft_garden_security() -> None:
    print("=== Garden Security System ===")

    rose = Plant("Rose", 15.0, 10)
    print(f"Plant created: {rose.name}: {rose.get_height():.1f}cm,"
          f"{rose.get_age()} days old")

    rose.set_height(25.0)
    rose.set_age(30)

    rose.set_height(-5.0)

    rose.set_age(-2)

    print(f"Current state: {rose.name}: {rose.get_height():.1f}cm, "
          f"{rose.get_age()} days old")


if __name__ == "__main__":
    ft_garden_security()
