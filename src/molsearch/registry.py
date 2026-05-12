from __future__ import annotations

from pathlib import Path
from typing import Iterable

from .paths import REGISTRY_ROOT
from .tabular import load_csv, search_records


REGISTRY_PATH = REGISTRY_ROOT / "molecules.csv"


def load_registry(path: Path | None = None) -> list[dict[str, str]]:
    registry_path = path or REGISTRY_PATH
    return load_csv(registry_path)


def search_registry(records: Iterable[dict[str, str]], query: str) -> list[dict[str, str]]:
    return search_records(records, query)
