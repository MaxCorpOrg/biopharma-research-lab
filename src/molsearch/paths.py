from __future__ import annotations

from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
DOCS_ROOT = REPO_ROOT / "docs"
REGISTRY_ROOT = REPO_ROOT / "data" / "registry"
RESULTS_ROOT = REPO_ROOT / "results"
TEMPLATES_ROOT = DOCS_ROOT / "09-templates"
LAB_CASES_ROOT = RESULTS_ROOT / "lab-cases"
