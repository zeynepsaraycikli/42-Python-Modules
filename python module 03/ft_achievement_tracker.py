import random

achievements = [
    "Crafting Genius",
    "World Savior",
    "Master Explorer",
    "Collector Supreme",
    "Untouchable",
    "Boss Slayer",
    "Strategist",
    "Speed Runner",
    "Survivor",
    "Treasure Hunter",
    "First Steps",
    "Sharp Mind",
    "Hidden Path Finder",
    "Unstoppable",
]


def gen_player_achievements() -> set[str]:
    num_achievements = random.randint(3, 5)
    chosen = random.sample(achievements, num_achievements)
    return set(chosen)


def ft_achievement_tracker() -> None:
    print("=== Achievement Tracker System ===\n")

    Alice = gen_player_achievements()
    print(f"Player Alice: {Alice}")
    Bob = gen_player_achievements()
    print(f"Player Bob: {Bob}")
    Charlie = gen_player_achievements()
    print(f"Player Charlie: {Charlie}")
    Dylan = gen_player_achievements()
    print(f"Player Dylan: {Dylan}")

    All = Alice.union(Bob, Charlie, Dylan)
    print(f"\nAll distinct achievements: {All}")

    common = Alice.intersection(Bob, Charlie, Dylan)
    print(f"\nCommon achievements: {common}\n")

    different = Alice.difference(Bob, Charlie, Dylan)
    print(f"Only Alice has: {different}")

    different = Bob.difference(Alice, Charlie, Dylan)
    print(f"Only Bob has: {different}")

    different = Charlie.difference(Bob, Alice, Dylan)
    print(f"Only Charlie has: {different}")

    different = Dylan.difference(Bob, Charlie, Alice)
    print(f"Only Dylan has: {different}\n")

    different = set(achievements).difference(Alice)
    print(f"Alice is missing: {different}")

    different = set(achievements).difference(Bob)
    print(f"Bob is missing: {different}")

    different = set(achievements).difference(Charlie)
    print(f"Charlie is missing: {different}")

    different = set(achievements).difference(Dylan)
    print(f"Dylan is missing: {different}")


if __name__ == "__main__":
    ft_achievement_tracker()
