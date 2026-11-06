class Plant:
    class Analytics:
        def __init__(self) -> None:
            self.grow_calls = 0
            self.age_calls = 0
            self.show_calls = 0
        def record_grow(self) -> None:
            self.grow_calls += 1
        def record_age(self) -> None:
            self.age_calls += 1
        def record_show(self) -> None:
            self.show_calls += 1
        def print_stats(self) -> None:
            print(
                f"Stats: {self.grow_calls} grow, "
                f"{self.age_calls} age, "
                f"{self.show_calls} show"
            )
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = float(height)
        self.age_days = int(age)
        self._analytics = self.Analytics()
    @staticmethod
    def is_older_than_a_year(age_days: int) -> bool:
        return age_days > 365
    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)
    def grow(self, amount: float = 1.0) -> None:
        self._analytics.record_grow()
        self.height += amount
    def age(self, days: int = 1) -> None:
        self._analytics.record_age()
        self.age_days += days
    def show(self) -> None:
        self._analytics.record_show()
        print(f"{self.name}: {self.height:.1f}cm, {self.age_days} days old")
    def display_metrics(self) -> None:
        self._analytics.print_stats()
class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.is_blooming = False
    def bloom(self) -> None:
        self.is_blooming = True
    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if self.is_blooming:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")
class Tree(Plant):
    class TreeAnalytics(Plant.Analytics):
        def __init__(self) -> None:
            super().__init__()
            self.shade_calls = 0
        def record_shade(self) -> None:
            self.shade_calls += 1
        def print_stats(self) -> None:
            super().print_stats()
            print(f" {self.shade_calls} shade")
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        trunk_diameter: float,
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = float(trunk_diameter)
        self._analytics = self.TreeAnalytics()
    def produce_shade(self) -> None:
        self._analytics.record_shade()
        print(
            f"Tree {self.name} now produces a shade of {self.height:.1f}cm "
            f"long and {self.trunk_diameter:.1f}cm wide."
        )
    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")
class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str,
        seed_count: int = 42,
    ) -> None:
        super().__init__(name, height, age, color)
        self.seed_count = seed_count
    @property
    def current_seeds(self) -> int:
        return self.seed_count if self.is_blooming else 0
    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.current_seeds}")
def display_analytics(plant_instance: Plant) -> None:
    plant_instance.display_metrics()
def main() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_a_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_than_a_year(400)}")
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[statistics for Rose]")
    display_analytics(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8.0)
    rose.bloom()
    rose.show()
    print("[statistics for Rose]")
    display_analytics(rose)
    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[statistics for Oak]")
    display_analytics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    display_analytics(oak)
    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow", seed_count=42)
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30.0)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    print("[statistics for Sunflower]")
    display_analytics(sunflower)
    print("=== Anonymous")
    anon = Plant.anonymous()
    anon.show()
    print("[statistics for Unknown plant]")
    display_analytics(anon)
if __name__ == "__main__":
    main()