import random

INITIAL_PLAYERS = [
    "Alice",
    "bob",
    "Charlie",
    "dylan",
    "Emma",
    "Gregory",
    "john",
    "kevin",
    "Liam",
]


def data_alchemist() -> None:
    print("=== Game Data Alchemist ===")

    players = list(INITIAL_PLAYERS)
    print(f"Initial list of players: {players}")

    capitalized_names = [name.capitalize() for name in players]
    print(f"New list with all names capitalized: {capitalized_names}")

    already_capitalized = [name for name in players if name[0].isupper()]
    print(f"New list of capitalized names only: {already_capitalized}")

    score_dict = {name: random.randint(1, 1000) for name in capitalized_names}
    print(f"Score dict: {score_dict}")

    total_score = sum(score_dict.values())
    avg_score = total_score / len(score_dict) if len(score_dict) > 0 else 0.0
    print(f"Score average is {round(avg_score, 2)}")

    high_scores = {
        k: v for k, v in score_dict.items() if v > avg_score
    }
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    data_alchemist()
