from abc import ABC, abstractmethod

from ex3.capabilities import TransformCapability
from ex3.creatures import Creature


class InvalidCreatureError(Exception):
    def __init__(self, creature_name: str, strategy_name: str) -> None:
        super().__init__(
            f"Invalid Creature '{creature_name}' for this "
            f"{strategy_name} strategy"
        )


class BattleStrategy(ABC):
    def __init__(self, name: str) -> None:
        self.name: str = name

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass

    @abstractmethod
    def act(self, creature: Creature) -> None:
        pass


class NormalStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__("normal")

    def is_valid(self, creature: Creature) -> bool:
        return True

    def act(self, creature: Creature) -> None:
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    def __init__(self) -> None:
        super().__init__("aggressive")

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        if not isinstance(creature, TransformCapability):
            raise InvalidCreatureError(creature.name, self.name)
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())
