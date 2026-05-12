from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable

from .paths import REGISTRY_ROOT


def registry_path(name: str) -> Path:
    return REGISTRY_ROOT / f"{name}.csv"


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def load_named_registry(name: str) -> list[dict[str, str]]:
    return load_csv(registry_path(name))


def search_records(records: Iterable[dict[str, str]], query: str) -> list[dict[str, str]]:
    normalized = query.strip().lower()
    if not normalized:
        return list(records)

    results: list[dict[str, str]] = []
    for record in records:
        haystack = " ".join(str(value) for value in record.values()).lower()
        if normalized in haystack:
            results.append(record)
    return results
