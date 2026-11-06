class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = float(height)
        self.age_days = int(age)
    def grow(self, amount: float = 1.0) -> None:
        self.height += amount
    def age(self, days: int = 1) -> None:
        self.age_days += days
    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age_days} days old")
class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.is_blooming = False
    def bloom(self) -> None:
        self.is_blooming = True
    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.is_blooming:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")
class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        trunk_diameter: float,
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = float(trunk_diameter)
    def produce_shade(self) -> None:
        print(
            f"Tree {self.name} now produces a shade of {self.height:.1f}cm "
            f"long and {self.trunk_diameter:.1f}cm wide."
        )
    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")
class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str,
    ) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = 0
    def grow(self, amount: float = 1.0) -> None:
        super().grow(amount)
        self.nutritional_value += 1
    def age(self, days: int = 1) -> None:
        super().age(days)
        self.nutritional_value += days
    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")
def main() -> None:
    print("=== Garden Plant Types ===")
    print(" === Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print(" [asking the rose to bloom]")
    rose.bloom()
    rose.show()
    print(" === Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print(" [asking the oak to produce shade]")
    oak.produce_shade()
    print(" === Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    tomato.height += 42.0
    tomato.age(20)
    tomato.show()
if __name__ == "__main__":
    main()