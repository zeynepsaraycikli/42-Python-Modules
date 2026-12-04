import sys


def ft_score_analytics() -> None:
    print("=== Player Score Analytics ===")
    raw_args = sys.argv[1:]
    scores: list[int] = []
    for arg in raw_args:
        try:
            val = int(arg)
            scores += [val]
        except ValueError:
            print(f"Invalid parameter: '{arg}'")
    if len(scores) == 0:
        print(
            "No scores provided. "
            "Usage: python3 ft_score_analytics.py <score1> <score2> ..."
        )
        return
    print(f"Scores processed: {scores}")
    total_players = len(scores)
    total_score = sum(scores)
    avg_score = total_score / total_players
    high_score = max(scores)
    low_score = min(scores)
    score_range = high_score - low_score
    print(f"Total players: {total_players}")
    print(f"Total score: {total_score}")
    print(f"Average score: {avg_score}")
    print(f"High score: {high_score}")
    print(f"Low score: {low_score}")
    print(f"Score range: {score_range}")


if __name__ == "__main__":
    ft_score_analytics()
