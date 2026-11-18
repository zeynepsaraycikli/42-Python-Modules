from ex3 import (
    CreatureFactory,
    MutantFactory,
    SpiderFactory,
)
from ex4 import (
    AggressiveStrategy,
    BattleStrategy,
    NormalStrategy,
)


def battle(
    opponents: list[tuple[CreatureFactory, BattleStrategy]],
) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    for i, (factory1, strat1) in enumerate(opponents):
        for factory2, strat2 in opponents[i + 1:]:
            fighter1 = factory1.create_base()
            fighter2 = factory2.create_base()

            print("\n* Battle *")
            print(fighter1.describe())
            print("vs.")
            print(fighter2.describe())
            print("now fight!")
            try:
                strat1.act(fighter1)
                strat2.act(fighter2)
            except Exception as e:
                print(f"Battle error, aborting tournament: {e}")
                return


if __name__ == "__main__":
    mutant_factory = MutantFactory()
    spider_factory = SpiderFactory()
    normal_strat = NormalStrategy()
    aggressive_strat = AggressiveStrategy()

    print("Tournament 0 (basic)")
    print(" [ (Logan+Normal), (PeterParker+Aggressive) ]")
    opponents_0: list[tuple[CreatureFactory, BattleStrategy]] = [
        (mutant_factory, normal_strat),
        (spider_factory, aggressive_strat),
    ]
    battle(opponents_0)
    print()

    print("Tournament 1 (error)")
    print(" [ (PeterParker+Aggressive), (Logan+Aggressive) ]")
    opponents_1: list[tuple[CreatureFactory, BattleStrategy]] = [
        (spider_factory, aggressive_strat),
        (mutant_factory, aggressive_strat),
    ]
    battle(opponents_1)
