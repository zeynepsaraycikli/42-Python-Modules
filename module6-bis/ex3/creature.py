from abc import ABC, abstractmethod
from .capability import TransformCapability


class Creature(ABC):

    def __init__(self, name: str, power_type: str) -> None:
        super().__init__()
        self.name: str = name
        self.power_type: str = power_type

    def describe(self) -> str:
        return f"{self.name} is a {self.power_type} type Creature"

    @abstractmethod
    def attack(self) -> str:
        pass


class Logan(Creature):

    def __init__(self) -> None:
        super().__init__("Logan", "Mutant")

    def attack(self) -> str:
        return f"{self.name} attacks with claws!"


class Wolverine(Creature):

    def __init__(self) -> None:
        super().__init__("Wolverine", "Mutant/Metal")

    def attack(self) -> str:
        return f"{self.name} attacks with metal claws!"


class PeterParker(Creature, TransformCapability):

    def __init__(self) -> None:
        super().__init__("PeterParker", "Spider")

    def transform(self) -> str:
        self.is_transformed = True
        return f"{self.name} changes into Spider form!"

    def revert(self) -> str:
        self.is_transformed = False
        return f"{self.name} goes back to normal."

    def attack(self) -> str:
        if self.is_transformed:
            return f"{self.name} makes a strong web attack!"
        return f"{self.name} attacks normally."


class SpiderMan(Creature, TransformCapability):

    def __init__(self) -> None:
        super().__init__("SpiderMan", "Spider/Venom")

    def transform(self) -> str:
        self.is_transformed = True
        return f"{self.name} changes into Venom form!"

    def revert(self) -> str:
        self.is_transformed = False
        return f"{self.name} goes back to normal."

    def attack(self) -> str:
        if self.is_transformed:
            return f"{self.name} makes a big Venom attack!"
        return f"{self.name} attacks normally."
