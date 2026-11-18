from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):

    def __init__(self) -> None:
        self.name: str = "Data Processor"
        self._data_list: list[str] = []
        self._data_num: int = 0
        self._total_processed: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        extracted_data: str = self._data_list.pop(0)
        current_num: int = self._data_num
        self._data_num += 1
        return current_num, extracted_data


class NumericProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__()
        self.name = "Numeric Processor"

    def validate(self, data: Any) -> bool:
        return type(data) in (int, float) or (
            isinstance(data, list)
            and len(data) > 0
            and all(type(x) in (int, float) for x in data)
        )

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if isinstance(data, list):
            self._total_processed += len(data)
            self._data_list.extend(str(d) for d in data)
        else:
            self._total_processed += 1
            self._data_list.append(str(data))


class TextProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__()
        self.name = "Text Processor"

    def validate(self, data: Any) -> bool:
        return isinstance(data, str) or (
            isinstance(data, list)
            and len(data) > 0
            and all(isinstance(x, str) for x in data)
        )

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        if isinstance(data, list):
            self._total_processed += len(data)
            self._data_list.extend(data)
        else:
            self._total_processed += 1
            self._data_list.append(data)


class LogProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__()
        self.name = "Log Processor"

    def _is_str_dict(self, item: Any) -> bool:
        return (
            isinstance(item, dict)
            and len(item) > 0
            and all(
                isinstance(k, str) and isinstance(v, str)
                for k, v in item.items()
            )
        )

    def validate(self, data: Any) -> bool:
        return self._is_str_dict(data) or (
            isinstance(data, list)
            and len(data) > 0
            and all(self._is_str_dict(x) for x in data)
        )

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        if isinstance(data, list):
            self._total_processed += len(data)
            self._data_list.extend(": ".join(item.values()) for item in data)
        else:
            self._total_processed += 1
            self._data_list.append(": ".join(data.values()))


class DataStream:

    def __init__(self) -> None:
        print("Initialize Data Stream...")
        self.processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for item in stream:
            for proc in self.processors:
                if proc.validate(item):
                    proc.ingest(item)
                    break
            else:
                print(
                    f"DataStream error - Can't process element in stream: "
                    f"{item}"
                )

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self.processors:
            print("No processor found, no data")
        else:
            for processor in self.processors:
                print(
                    f"{processor.name}: total "
                    f"{processor._total_processed} items processed, "
                    f"remaining {len(processor._data_list)} on processor"
                )


if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===\n")
    data_stream = DataStream()
    data_stream.print_processors_stats()

    print("\nRegistering Numeric Processor\n")
    numeric_proc = NumericProcessor()
    data_stream.register_processor(numeric_proc)

    batch = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {
                "log_level": "WARNING",
                "log_message": "Telnet access! Use ssh instead",
            },
            {
                "log_level": "INFO",
                "log_message": "User wil is connected",
            },
        ],
        42,
        ["Hi", "five"],
    ]

    print(f"Send first batch of data on stream: {batch}")
    data_stream.process_stream(batch)
    data_stream.print_processors_stats()

    print("\nRegistering other data processors")
    text_proc = TextProcessor()
    log_proc = LogProcessor()
    data_stream.register_processor(text_proc)
    data_stream.register_processor(log_proc)

    print("Send the same batch again")
    data_stream.process_stream(batch)
    data_stream.print_processors_stats()

    print(
        "\nConsume some elements from the data processors: "
        "Numeric 3, Text 2, Log 1"
    )
    for _ in range(3):
        numeric_proc.output()
    for _ in range(2):
        text_proc.output()
    for _ in range(1):
        log_proc.output()

    data_stream.print_processors_stats()
