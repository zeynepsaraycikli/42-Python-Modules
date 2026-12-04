import random


def ft_data_alchemist() -> None:
    print("=== Game Data Alchemist ===")

    players = [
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
    print(f"Initial list of players: {players}")

    capitalized_names = [name.capitalize() for name in players]
    print(f"New list with all names capitalized: {capitalized_names}")

    already_capitalized = [name for name in players if name[0].istitle()]
    print(f"New list of capitalized names only: {already_capitalized}")

    score_dict = {name: random.randint(1, 1000) for name in capitalized_names}
    print(f"Score dict: {score_dict}")

    total_score = sum(score_dict.values())
    avarage_score = (
        total_score / len(score_dict) if len(score_dict) > 0 else 0.0
    )
    print(f"Score average is {round(avarage_score, 2)}")

    high_scores = {
        key: value for key, value in score_dict.items()
        if value > avarage_score
    }
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    ft_data_alchemist()
