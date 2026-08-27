"""Utility functions."""

import json
import os
from typing import Any


class DataProcessor:
    """Does too many things."""

    def __init__(self):
        self.data = []
        self.results = []
        self.errors = []
        self.config = {}
        self.cache = {}

    def load(self, path: str) -> None:
        with open(path) as f:
            self.data = json.load(f)

    def save(self, path: str) -> None:
        with open(path, "w") as f:
            json.dump(self.data, f)

    def process(self) -> None:
        for item in self.data:
            try:
                result = self._transform(item)
                self.results.append(result)
            except Exception as e:
                self.errors.append(str(item))

    def _transform(self, item: dict) -> dict:
        return {k: v.upper() if isinstance(v, str) else v for k, v in item.items()}

    def validate(self) -> bool:
        return len(self.errors) == 0

    def clear_cache(self) -> None:
        self.cache.clear()

    def get_stats(self) -> dict:
        return {"total": len(self.data), "processed": len(self.results), "errors": len(self.errors)}


def normalize_data(data: list[dict]) -> list[dict]:
    """Normalize string values in dicts."""
    normalized = []
    for item in data:
        new_item = {}
        for k, v in item.items():
            if isinstance(v, str):
                new_item[k] = v.upper()
            else:
                new_item[k] = v
        normalized.append(new_item)
    return normalized


def get_env(key: str, default: str = "") -> str:
    """Get env var."""
    return os.environ.get(key, default)
