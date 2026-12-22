"""Ports (protocols) that the application depends on."""

from typing import Protocol


class WardrobeRepository(Protocol):
    def load(self) -> list[dict]:
        ...


class WeatherProvider(Protocol):
    def forecast(self, city: str, date: str, start_hour: int, hours: int) -> dict:
        ...


class LLMClient(Protocol):
    model: str

    def post(self, path: str, payload: dict) -> dict:
        ...

    def parse_json(self, text: str) -> dict:
        ...

    def ask(self, system: str, user: str, max_tokens: int = 1800,
            temperature: float = 0.3, retries: int = 1) -> dict:
        ...


class AestheticCache(Protocol):
    def get(self, key: str) -> dict | None:
        ...

    def set(self, key: str, value: dict) -> None:
        ...


class RunLog(Protocol):
    def append(self, entry: dict) -> None:
        ...

    def read_entries(self) -> list[dict]:
        ...


class WeatherCache(Protocol):
    def load(self) -> dict:
        ...

    def save(self, cache: dict) -> None:
        ...
