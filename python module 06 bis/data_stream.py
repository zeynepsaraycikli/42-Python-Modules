from abc import ABC, abstractmethod
from typing import Any


def is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def is_log_entry(value: Any) -> bool:
    if not isinstance(value, dict) or len(value) == 0:
        return False
    return all(
        isinstance(key, str) and isinstance(item, str)
        for key, item in value.items()
    )


def format_log_entry(entry: dict[str, str]) -> str:
    if "log_level" in entry and "log_message" in entry:
        return f"{entry['log_level']}: {entry['log_message']}"
    return ", ".join(f"{key}: {item}" for key, item in entry.items())


class DataProcessor(ABC):
    def __init__(self, title: str) -> None:
        self.title: str = title
        self.queue: list[str] = []
        self.total_ingested: int = 0
        self.total_extracted: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if len(self.queue) == 0:
            raise IndexError("No data left to extract")
        rank = self.total_extracted
        self.total_extracted += 1
        return rank, self.queue.pop(0)

    def remaining(self) -> int:
        return len(self.queue)

    def store(self, items: list[str]) -> None:
        self.queue.extend(items)
        self.total_ingested += len(items)


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__("Numeric Processor")

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return len(data) > 0 and all(is_number(item) for item in data)
        return is_number(data)

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        numbers: list[int | float]
        if isinstance(data, list):
            numbers = data
        else:
            numbers = [data]
        self.store([str(number) for number in numbers])


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__("Text Processor")

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return len(data) > 0 and all(
                isinstance(item, str) for item in data
            )
        return isinstance(data, str)

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        if isinstance(data, list):
            self.store(list(data))
        else:
            self.store([data])


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__("Log Processor")

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return len(data) > 0 and all(is_log_entry(item) for item in data)
        return is_log_entry(data)

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        entries: list[dict[str, str]]
        if isinstance(data, list):
            entries = data
        else:
            entries = [data]
        self.store([format_log_entry(entry) for entry in entries])


class DataStream:
    def __init__(self) -> None:
        self.processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.processors.append(proc)

    def find_processor(self, element: Any) -> DataProcessor | None:
        for proc in self.processors:
            if proc.validate(element):
                return proc
        return None

    def process_stream(self, stream: list[Any]) -> None:
        for element in stream:
            proc = self.find_processor(element)
            if proc is None:
                print(
                    "DataStream error - Can't process element in stream: "
                    f"{element}"
                )
                continue
            try:
                proc.ingest(element)
            except (ValueError, TypeError) as error:
                print(f"DataStream error - {error}: {element}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if len(self.processors) == 0:
            print("No processor found, no data")
            return
        for proc in self.processors:
            print(
                f"{proc.title}: total {proc.total_ingested} items "
                f"processed, remaining {proc.remaining()} on processor"
            )


def consume(proc: DataProcessor, count: int) -> None:
    for _ in range(count):
        if proc.remaining() == 0:
            break
        proc.output()


def main() -> None:
    print("=== Code Nexus - Data Stream ===")

    print("\nInitialize Data Stream...")
    stream = DataStream()
    stream.print_processors_stats()

    print("\nRegistering Numeric Processor")
    numeric = NumericProcessor()
    stream.register_processor(numeric)

    batch: list[Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {"log_level": "WARNING",
             "log_message": "Telnet access! Use ssh instead"},
            {"log_level": "INFO", "log_message": "User wil is connected"},
        ],
        42,
        ["Hi", "five"],
    ]
    print(f"\nSend first batch of data on stream: {batch}")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nRegistering other data processors")
    text = TextProcessor()
    logs = LogProcessor()
    stream.register_processor(text)
    stream.register_processor(logs)
    print("Send the same batch again")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nConsume some elements from the data processors: "
          "Numeric 3, Text 2, Log 1")
    consume(numeric, 3)
    consume(text, 2)
    consume(logs, 1)
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
