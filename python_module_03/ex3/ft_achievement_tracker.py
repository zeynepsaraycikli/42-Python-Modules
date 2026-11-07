import random

ALL_ACHIEVEMENTS = [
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
    num_achievements = random.randint(5, 9)
    chosen = random.sample(ALL_ACHIEVEMENTS, num_achievements)
    return set(chosen)


def achievement_tracker() -> None:
    print("=== Achievement Tracker System ===")

    players: dict[str, set[str]] = {
        "Alice": gen_player_achievements(),
        "Bob": gen_player_achievements(),
        "Charlie": gen_player_achievements(),
        "Dylan": gen_player_achievements(),
    }

    for name, achs in players.items():
        print(f"Player {name}: {achs}")

    # Track unique achievements among all the players (union of all players)
    all_unlocked: set[str] = set()
    for achs in players.values():
        all_unlocked = all_unlocked.union(achs)
    print(f"All distinct achievements: {all_unlocked}")

    # Find achievements shared by all players (intersection)
    player_sets = list(players.values())
    common_achs: set[str] = player_sets[0].copy()
    for s in player_sets[1:]:
        common_achs = common_achs.intersection(s)
    print(f"Common achievements: {common_achs}")

    # For each player, spot the achievements no one else has
    for name, achs in players.items():
        others_union: set[str] = set()
        for other_name, other_achs in players.items():
            if other_name != name:
                others_union = others_union.union(other_achs)
        unique_to_player = achs.difference(others_union)
        print(f"Only {name} has: {unique_to_player}")

    # For each player, list the missing achievements to have them all
    all_possible = set(ALL_ACHIEVEMENTS)
    for name, achs in players.items():
        missing = all_possible.difference(achs)
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    achievement_tracker()
