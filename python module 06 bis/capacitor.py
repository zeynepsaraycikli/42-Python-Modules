from ex3 import TransformCreatureFactory
from ex3.capabilities import TransformCapability
from ex3.creatures import Creature


def exercise(creature: Creature) -> None:
    print(creature.describe())
    print(creature.attack())
    if isinstance(creature, TransformCapability):
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())


def main() -> None:
    factory = TransformCreatureFactory()
    print("Testing Creature with transform capability")
    print(" base:")
    exercise(factory.create_base())
    print(" evolved:")
    exercise(factory.create_evolved())


if __name__ == "__main__":
    main()
