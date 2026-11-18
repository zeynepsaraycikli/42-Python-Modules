from ex3 import SpiderFactory
from ex3.capability import TransformCapability
from ex3.creature import Creature


def test_transform(label: str, fighter: Creature) -> None:
    print(f" {label}:")
    print(fighter.describe())
    print(fighter.attack())
    if isinstance(fighter, TransformCapability):
        print(fighter.transform())
        print(fighter.attack())
        print(fighter.revert())


if __name__ == "__main__":
    print("Testing Creature with transform capability")
    spider_factory = SpiderFactory()
    base_fighter = spider_factory.create_base()
    evolved_fighter = spider_factory.create_evolved()

    test_transform("base", base_fighter)
    test_transform("evolved", evolved_fighter)
