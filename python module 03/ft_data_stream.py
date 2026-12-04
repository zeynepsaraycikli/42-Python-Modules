import random
import typing

players = ["alice", "bob", "charlie", "dylan"]
actions = [
    "run",
    "eat",
    "sleep",
    "grab",
    "move",
    "climb",
    "swim",
    "release",
    "use",
]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        name = random.choice(players)
        action = random.choice(actions)
        yield (name, action)


def consume_event(
    event_list: list[tuple[str, str]],
) -> typing.Generator[tuple[str, str], None, None]:
    while len(event_list) > 0:
        index = random.randrange(len(event_list))
        event = event_list.pop(index)
        yield event


def ft_data_stream() -> None:
    print("=== Game Data Stream Processor ===")

    event_generator = gen_event()
    for i in range(1000):
        name, action = next(event_generator)
        print(f"Event {i}: Player {name} did action {action}")

    events_10: list[tuple[str, str]] = []
    for _ in range(10):
        events_10 += [(next(event_generator))]

    print(f"Built list of 10 events: {events_10}")

    for event in consume_event(events_10):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events_10}")


if __name__ == "__main__":
    ft_data_stream()
