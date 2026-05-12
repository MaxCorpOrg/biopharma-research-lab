from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .paths import DOCS_ROOT


@dataclass(frozen=True)
class DocumentMatch:
    path: Path
    line_number: int
    line: str


def iter_markdown_files(root: Path | None = None) -> list[Path]:
    docs_root = root or DOCS_ROOT
    return sorted(docs_root.rglob("*.md"))


def search_documents(query: str, root: Path | None = None, limit: int = 10) -> list[DocumentMatch]:
    normalized = query.strip().lower()
    if not normalized:
        return []

    matches: list[DocumentMatch] = []
    for path in iter_markdown_files(root):
        with path.open("r", encoding="utf-8") as handle:
            for line_number, line in enumerate(handle, start=1):
                stripped = line.strip()
                if normalized in stripped.lower():
                    matches.append(
                        DocumentMatch(path=path, line_number=line_number, line=stripped)
                    )
                    if len(matches) >= limit:
                        return matches
    return matches
