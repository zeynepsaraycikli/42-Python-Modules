from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import (
    AggressiveStrategy,
    BattleStrategy,
    InvalidCreatureError,
    NormalStrategy,
)

Opponent = tuple[CreatureFactory, BattleStrategy]


def opponent_label(opponent: Opponent) -> str:
    factory, strategy = opponent
    return f"({factory.create_base().name}+{strategy.name.capitalize()})"


def battle(opponents: list[Opponent]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    fighters = [
        (factory.create_base(), strategy) for factory, strategy in opponents
    ]
    try:
        for i in range(len(fighters)):
            for j in range(i + 1, len(fighters)):
                first, first_strategy = fighters[i]
                second, second_strategy = fighters[j]
                print("\n* Battle *")
                print(first.describe())
                print(" vs.")
                print(second.describe())
                print(" now fight!")
                first_strategy.act(first)
                second_strategy.act(second)
    except InvalidCreatureError as error:
        print(f"Battle error, aborting tournament: {error}")


def run_tournament(title: str, opponents: list[Opponent]) -> None:
    print(title)
    labels = ", ".join(opponent_label(opponent) for opponent in opponents)
    print(f" [ {labels} ]")
    battle(opponents)


def main() -> None:
    flame = FlameFactory()
    transform = TransformCreatureFactory()
    normal = NormalStrategy()
    aggressive = AggressiveStrategy()

    run_tournament(
        "Tournament 0 (basic)",
        [(flame, normal), (transform, aggressive)],
    )
    print()
    run_tournament(
        "Tournament 1 (error)",
        [(transform, aggressive), (flame, aggressive)],
    )
    print()
    run_tournament(
        "Tournament 2 (round robin)",
        [(flame, normal), (transform, aggressive), (transform, normal)],
    )


if __name__ == "__main__":
    main()
