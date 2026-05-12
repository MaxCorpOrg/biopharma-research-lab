from __future__ import annotations


def score_record(record: dict[str, str]) -> float:
    evidence = float(record["evidence_score"])
    safety = float(record["safety_score"])
    manufacturability = float(record["manufacturability_score"])
    return round((evidence * 0.4) + (safety * 0.3) + (manufacturability * 0.3), 2)
