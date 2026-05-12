# Scoring Framework

## Purpose

Provide a transparent first-pass ranking for candidate molecules.

## Default Formula

`total_score = evidence_score * 0.4 + safety_score * 0.3 + manufacturability_score * 0.3`

## Interpretation

- Higher score suggests better readiness for structured review
- Score does not replace scientific judgment
- Missing metadata blocks advancement regardless of score

## Review Output

Each review should include:

- Candidate ranking
- Major uncertainties
- Recommended next decision
