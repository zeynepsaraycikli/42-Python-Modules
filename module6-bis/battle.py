from ex3 import (
    CreatureFactory,
    MutantFactory,
    SpiderFactory,
)


def test_factory(factory: CreatureFactory) -> None:
    print("Testing factory")
    base_fighter = factory.create_base()
    print(base_fighter.describe())
    print(base_fighter.attack())
    evolved_fighter = factory.create_evolved()
    print(evolved_fighter.describe())
    print(evolved_fighter.attack())


def test_battle(
    factory1: CreatureFactory, factory2: CreatureFactory
) -> None:
    print("Testing battle")
    fighter1 = factory1.create_base()
    fighter2 = factory2.create_base()
    print(fighter1.describe())
    print("vs.")
    print(fighter2.describe())
    print("fight!")
    print(fighter1.attack())
    print(fighter2.attack())


if __name__ == "__main__":
    mutant_factory = MutantFactory()
    spider_factory = SpiderFactory()

    test_factory(mutant_factory)
    print()
    test_factory(spider_factory)
    print()
    test_battle(mutant_factory, spider_factory)
