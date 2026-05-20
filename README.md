# Biopharma Research Lab

Local repository for a scientific laboratory focused on structured research of peptide candidates, growth-hormone-axis programs, and broader molecule discovery workflows.

The repository now also contains a virtual multi-agent laboratory layer for:

- drafting technical assignments for RUO analytical or discovery work
- assembling technical reports and preliminary research answers
- coordinating literature search, molecule analysis, high-level route review, analytical planning, and dossier review inside one structured workflow

The repository is now organized around two active investigative lines:

- `LipoLong / PDBSN` as a peptide-lipomodulator hypothesis track
- `Somalong / Madcore` as a GH/IGF-inspired characterization track

## Objectives

- Maintain a controlled documentation system for research programs.
- Centralize molecule registration, triage, and prioritization.
- Separate governance, operations, data, analysis, and code.
- Keep the repository ready for expansion into screening, literature review, and candidate tracking.

## Repository Layout

- `docs/` laboratory documentation, governance, program definitions, templates
- `data/` raw, interim, processed, and registry datasets
- `src/molsearch/` local package for registry search, document search, and dashboards
- `notebooks/` exploratory analysis space
- `references/` literature and external materials
- `results/` generated reports and review outputs
- `scripts/` helper scripts for local execution
- `tests/` basic validation for scoring logic
- `agents/` role cards for the virtual laboratory team
- `LAB_START_HERE_RU.md` Russian operator handoff for the virtual laboratory layer

## Initial Research Tracks

- `peptides` peptide scaffold and candidate evaluation
- `growth-hormone-axis` growth hormone pathway and endocrine-axis programs
- `molecule-discovery` broader screening and hit triage

## Local Usage

```powershell
cd C:\biopharma-research-lab
$env:PYTHONPATH = "C:\biopharma-research-lab\src"
python -m molsearch.cli summary
python -m molsearch.cli list
python -m molsearch.cli search --query peptide
python -m molsearch.cli top --limit 5
python -m molsearch.cli docs --query PDBSN
python -m molsearch.cli tasks
python -m molsearch.cli samples
python -m molsearch.cli sources --query Madcore
python -m molsearch.cli regulatory
python -m molsearch.cli lab-agents
python -m molsearch.cli lab-workflow
python -m molsearch.cli lab-init-case --case-id CASE-001 --title "PDBSN comparator question" --program peptides --question "Какие аналитические и документальные шаги нужны для проверки идентичности и comparator-панели?"
```

## Operating Principles

- All new programs start in `docs/03-programs/`.
- All candidate molecules are registered in `data/registry/molecules.csv`.
- All experiment or study concepts must reference a documented objective and owner.
- Any wet-lab protocol, regulated work, or vendor-specific process requires prior review under `docs/02-governance/`.
- This repository is for analytical, documentary, and RUO planning support only. It is not a manufacturing or human-use playbook.

## Key Working Files

- `MARK-CAPITAL.md` mandatory first-read operating brief for every future agent session
- `AGENTS.md` operating rules for future scientific agents
- `docs/11-lab-briefs/` safe lab-facing analytical briefs and document requests
- `data/registry/sources.csv` indexed source inventory
- `data/registry/regulatory_artifacts.csv` declarations, TU claims, and trademark mappings
- `docs/01-organization/virtual-lab-team.md` virtual staff map for the in-repo laboratory
- `docs/04-operations/virtual-lab-workflow.md` stage-by-stage flow from intake to report
- `docs/05-protocols/safe-chemistry-research-boundaries.md` non-negotiable chemistry and drug-safety boundaries
- `results/lab-cases/` generated case folders with intake, technical assignment, report, preliminary answer, and handoff artifacts
