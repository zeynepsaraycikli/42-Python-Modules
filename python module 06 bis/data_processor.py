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


def extract_values(processor: DataProcessor, count: int, label: str) -> None:
    print(f"  Extracting {count} value{'s' if count > 1 else ''}...")
    for _ in range(count):
        rank, value = processor.output()
        print(f"  {label} {rank}: {value}")


def main() -> None:
    print("=== Code Nexus - Data Processor ===")

    print("\nTesting Numeric Processor...")
    numeric = NumericProcessor()
    print(f"  Trying to validate input '42': {numeric.validate(42)}")
    print(f"  Trying to validate input 'Hello': {numeric.validate('Hello')}")
    print("  Test invalid ingestion of string 'foo' without prior validation:")
    try:
        numeric.ingest("foo")
    except ValueError as error:
        print(f"  Got exception: {error}")
    numbers: list[int | float] = [1, 2, 3, 4, 5]
    print(f"  Processing data: {numbers}")
    numeric.ingest(numbers)
    extract_values(numeric, 3, "Numeric value")

    print("\nTesting Text Processor...")
    text = TextProcessor()
    print(f"  Trying to validate input '42': {text.validate(42)}")
    words = ["Hello", "Nexus", "World"]
    print(f"  Processing data: {words}")
    text.ingest(words)
    extract_values(text, 1, "Text value")

    print("\nTesting Log Processor...")
    logs = LogProcessor()
    print(f"  Trying to validate input 'Hello': {logs.validate('Hello')}")
    entries = [
        {"log_level": "NOTICE", "log_message": "Connection to server"},
        {"log_level": "ERROR", "log_message": "Unauthorized access!!"},
    ]
    print(f"  Processing data: {entries}")
    logs.ingest(entries)
    extract_values(logs, 2, "Log entry")


if __name__ == "__main__":
    main()
