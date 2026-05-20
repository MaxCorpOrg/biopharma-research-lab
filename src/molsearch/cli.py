from __future__ import annotations

import argparse
from pathlib import Path

from .documents import search_documents
from .lab import init_lab_case, load_lab_agent_roles, load_lab_workflow_steps
from .paths import DOCS_ROOT
from .registry import load_registry, search_registry
from .scoring import score_record
from .tabular import load_named_registry, search_records


def format_record(record: dict[str, str]) -> str:
    score = score_record(record)
    return (
        f'{record["molecule_id"]} | {record["name"]} | {record["program"]} | '
        f'{record["status"]} | score={score}'
    )


def format_registry_record(
    record: dict[str, str], columns: tuple[str, ...], label: str | None = None
) -> str:
    pieces = []
    if label:
        pieces.append(record[label])
    for column in columns:
        pieces.append(f"{column}={record[column]}")
    return " | ".join(pieces)


def relative_doc_path(path: Path) -> str:
    return str(path.relative_to(DOCS_ROOT))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Search and rank local molecule registry.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("list", help="List all registered molecules.")

    search_parser = subparsers.add_parser("search", help="Search registry by keyword.")
    search_parser.add_argument("--query", required=True, help="Keyword to match against any field.")

    top_parser = subparsers.add_parser("top", help="Show top ranked molecules.")
    top_parser.add_argument("--limit", type=int, default=10, help="Maximum number of rows.")

    docs_parser = subparsers.add_parser("docs", help="Search markdown documentation.")
    docs_parser.add_argument("--query", required=True, help="Keyword to match in docs.")
    docs_parser.add_argument("--limit", type=int, default=10, help="Maximum matches to print.")

    subparsers.add_parser("summary", help="Show a high-level dashboard.")
    subparsers.add_parser("tasks", help="Show prioritized research tasks.")
    subparsers.add_parser("samples", help="Show tracked samples.")
    subparsers.add_parser("comparators", help="Show comparator panel registry.")

    sources_parser = subparsers.add_parser("sources", help="Show indexed sources.")
    sources_parser.add_argument("--query", default="", help="Optional keyword filter.")

    subparsers.add_parser("regulatory", help="Show regulatory artifact registry.")
    subparsers.add_parser("lab-agents", help="Show the virtual laboratory staff registry.")
    subparsers.add_parser("lab-workflow", help="Show the virtual laboratory handoff chain.")

    init_case_parser = subparsers.add_parser(
        "lab-init-case",
        help="Create a new virtual laboratory case package.",
    )
    init_case_parser.add_argument("--case-id", required=True, help="Case identifier, e.g. CASE-001")
    init_case_parser.add_argument("--title", required=True, help="Human-readable case title")
    init_case_parser.add_argument("--program", required=True, help="Program or workstream label")
    init_case_parser.add_argument("--question", required=True, help="Primary research question")
    init_case_parser.add_argument(
        "--output-root",
        default="",
        help="Optional output root instead of results/lab-cases",
    )

    return parser


def cmd_list() -> int:
    for record in load_registry():
        print(format_record(record))
    return 0


def cmd_search(query: str) -> int:
    results = search_registry(load_registry(), query)
    for record in results:
        print(format_record(record))
    return 0


def cmd_top(limit: int) -> int:
    ranked = sorted(load_registry(), key=score_record, reverse=True)
    for record in ranked[:limit]:
        print(format_record(record))
    return 0


def cmd_docs(query: str, limit: int) -> int:
    results = search_documents(query=query, limit=limit)
    for match in results:
        print(f"{relative_doc_path(match.path)}:{match.line_number} | {match.line}")
    return 0


def cmd_summary() -> int:
    molecules = load_registry()
    tasks = load_named_registry("research_tasks")
    samples = load_named_registry("samples")
    comparators = load_named_registry("comparators")

    open_tasks = [task for task in tasks if task["status"] != "done"]
    critical_tasks = [task for task in open_tasks if task["priority"] == "critical"]
    planned_samples = [sample for sample in samples if sample["status"] == "planned"]

    print(f"molecules={len(molecules)}")
    print(f"comparators={len(comparators)}")
    print(f"samples={len(samples)}")
    print(f"open_tasks={len(open_tasks)}")
    print(f"critical_tasks={len(critical_tasks)}")
    print(f"planned_samples={len(planned_samples)}")
    return 0


def priority_rank(value: str) -> int:
    order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    return order.get(value, 9)


def cmd_tasks() -> int:
    tasks = sorted(
        load_named_registry("research_tasks"),
        key=lambda task: (priority_rank(task["priority"]), task["task_id"]),
    )
    for task in tasks:
        print(
            format_registry_record(
                task,
                columns=("workstream", "priority", "status", "owner", "next_action"),
                label="task_id",
            )
        )
    return 0


def cmd_samples() -> int:
    samples = sorted(
        load_named_registry("samples"),
        key=lambda sample: (priority_rank(sample["priority"]), sample["sample_id"]),
    )
    for sample in samples:
        print(
            format_registry_record(
                sample,
                columns=("name", "program", "status", "priority", "next_action"),
                label="sample_id",
            )
        )
    return 0


def cmd_comparators() -> int:
    comparators = sorted(
        load_named_registry("comparators"),
        key=lambda item: (priority_rank(item["priority"]), item["comparator_id"]),
    )
    for comparator in comparators:
        print(
            format_registry_record(
                comparator,
                columns=("name", "category", "program", "priority"),
                label="comparator_id",
            )
        )
    return 0


def tier_rank(value: str) -> int:
    order = {
        "primary_science": 0,
        "official_registry": 1,
        "official_site": 2,
        "secondary_science": 3,
        "reseller": 4,
        "search_snippet": 5,
    }
    return order.get(value, 9)


def cmd_sources(query: str) -> int:
    sources = load_named_registry("sources")
    filtered = search_records(sources, query)
    ranked = sorted(filtered, key=lambda item: (tier_rank(item["tier"]), item["source_id"]))
    for source in ranked:
        print(
            format_registry_record(
                source,
                columns=("topic", "kind", "tier", "title"),
                label="source_id",
            )
        )
    return 0


def cmd_regulatory() -> int:
    artifacts = sorted(
        load_named_registry("regulatory_artifacts"),
        key=lambda item: item["artifact_id"],
    )
    for artifact in artifacts:
        print(
            format_registry_record(
                artifact,
                columns=("subject", "artifact_type", "identifier", "status"),
                label="artifact_id",
            )
        )
    return 0


def cmd_lab_agents() -> int:
    for agent in load_lab_agent_roles():
        print(
            format_registry_record(
                agent,
                columns=("display_name", "discipline", "mission", "handoff_to"),
                label="agent_id",
            )
        )
    return 0


def cmd_lab_workflow() -> int:
    for step in load_lab_workflow_steps():
        print(
            format_registry_record(
                step,
                columns=("stage", "agent_id", "objective", "next_stage"),
                label="step_id",
            )
        )
    return 0


def cmd_lab_init_case(
    *,
    case_id: str,
    title: str,
    program: str,
    question: str,
    output_root: str,
) -> int:
    case_dir, artifacts = init_lab_case(
        case_id=case_id,
        title=title,
        program=program,
        question=question,
        output_root=Path(output_root).expanduser().resolve() if output_root else None,
    )
    print(f"case_dir={case_dir}")
    for artifact in artifacts:
        print(f"{artifact.path.name} | {artifact.description}")
    return 0


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "list":
        return cmd_list()
    if args.command == "search":
        return cmd_search(args.query)
    if args.command == "top":
        return cmd_top(args.limit)
    if args.command == "docs":
        return cmd_docs(args.query, args.limit)
    if args.command == "summary":
        return cmd_summary()
    if args.command == "tasks":
        return cmd_tasks()
    if args.command == "samples":
        return cmd_samples()
    if args.command == "comparators":
        return cmd_comparators()
    if args.command == "sources":
        return cmd_sources(args.query)
    if args.command == "regulatory":
        return cmd_regulatory()
    if args.command == "lab-agents":
        return cmd_lab_agents()
    if args.command == "lab-workflow":
        return cmd_lab_workflow()
    if args.command == "lab-init-case":
        return cmd_lab_init_case(
            case_id=args.case_id,
            title=args.title,
            program=args.program,
            question=args.question,
            output_root=args.output_root,
        )

    parser.error("Unknown command")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
