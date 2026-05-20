from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from .paths import LAB_CASES_ROOT, TEMPLATES_ROOT
from .tabular import load_named_registry


@dataclass(frozen=True)
class LabCaseArtifact:
    path: Path
    description: str


def load_lab_agent_roles() -> list[dict[str, str]]:
    return load_named_registry("lab_agent_roles")


def load_lab_workflow_steps() -> list[dict[str, str]]:
    return load_named_registry("lab_workflow_steps")


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = re.sub(r"-{2,}", "-", value).strip("-")
    return value or "case"


def render_template(template_text: str, context: dict[str, str]) -> str:
    rendered = template_text
    for key, value in context.items():
        rendered = rendered.replace(f"{{{{{key}}}}}", value)
    return rendered


def _read_template(name: str, template_root: Path | None = None) -> str:
    root = template_root or TEMPLATES_ROOT
    return (root / name).read_text(encoding="utf-8")


def init_lab_case(
    *,
    case_id: str,
    title: str,
    program: str,
    question: str,
    output_root: Path | None = None,
    template_root: Path | None = None,
) -> tuple[Path, list[LabCaseArtifact]]:
    root = output_root or LAB_CASES_ROOT
    case_dir = root / f"{case_id.lower()}-{slugify(title)}"
    if case_dir.exists():
        raise FileExistsError(f"Case directory already exists: {case_dir}")

    root.mkdir(parents=True, exist_ok=True)
    case_dir.mkdir(parents=True, exist_ok=False)

    context = {
        "CASE_ID": case_id,
        "TITLE": title,
        "PROGRAM": program,
        "QUESTION": question,
        "CREATED_AT_UTC": datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z"),
    }

    template_map = [
        (
            "virtual-lab-intake-template.md",
            "00-INTAKE-RU.md",
            "Intake brief and case framing",
        ),
        (
            "virtual-lab-technical-assignment-template.md",
            "01-TECHNICAL-ASSIGNMENT-RU.md",
            "RUO technical assignment draft",
        ),
        (
            "virtual-lab-technical-report-template.md",
            "02-TECHNICAL-REPORT-RU.md",
            "Technical report draft",
        ),
        (
            "virtual-lab-preliminary-research-answer-template.md",
            "03-PRELIMINARY-RESEARCH-ANSWER-RU.md",
            "Preliminary research answer draft",
        ),
        (
            "virtual-lab-agent-handoff-template.md",
            "04-AGENT-HANDOFF-RU.md",
            "Agent continuation handoff",
        ),
    ]

    artifacts: list[LabCaseArtifact] = []
    for template_name, target_name, description in template_map:
        rendered = render_template(_read_template(template_name, template_root), context)
        path = case_dir / target_name
        path.write_text(rendered.rstrip() + "\n", encoding="utf-8")
        artifacts.append(LabCaseArtifact(path=path, description=description))

    readme = case_dir / "README.md"
    readme.write_text(
        (
            f"# {title}\n\n"
            f"- case_id: `{case_id}`\n"
            f"- program: `{program}`\n"
            f"- created_at_utc: `{context['CREATED_AT_UTC']}`\n\n"
            "## Package Contents\n\n"
            "- `00-INTAKE-RU.md`\n"
            "- `01-TECHNICAL-ASSIGNMENT-RU.md`\n"
            "- `02-TECHNICAL-REPORT-RU.md`\n"
            "- `03-PRELIMINARY-RESEARCH-ANSWER-RU.md`\n"
            "- `04-AGENT-HANDOFF-RU.md`\n"
        ),
        encoding="utf-8",
    )
    artifacts.append(LabCaseArtifact(path=readme, description="Case package index"))

    return case_dir, artifacts
