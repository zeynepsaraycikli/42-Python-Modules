from abc import ABC, abstractmethod
from .creature import (
    Creature,
    Logan,
    PeterParker,
    SpiderMan,
    Wolverine,
)


class CreatureFactory(ABC):

    @abstractmethod
    def create_base(self) -> Creature:
        pass

    @abstractmethod
    def create_evolved(self) -> Creature:
        pass


class MutantFactory(CreatureFactory):

    def create_base(self) -> Creature:
        return Logan()

    def create_evolved(self) -> Creature:
        return Wolverine()


class SpiderFactory(CreatureFactory):

    def create_base(self) -> Creature:
        return PeterParker()

    def create_evolved(self) -> Creature:
        return SpiderMan()
