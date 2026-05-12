# Molecule Registry Schema

## File

`data/registry/molecules.csv`

## Columns

- `molecule_id` unique internal identifier
- `name` working candidate name
- `program` research track
- `molecule_class` broad class such as peptide or small_molecule
- `target_axis` biological or strategic axis
- `stage` current portfolio stage
- `evidence_score` literature and rationale strength
- `safety_score` high-level safety review confidence
- `manufacturability_score` sourcing or practical feasibility
- `priority` portfolio priority label
- `owner` functional owner
- `status` active, queued, archived
- `notes` freeform short note

## Data Quality Rules

- Scores use integer values from 1 to 5
- Priority uses `low`, `medium`, or `high`
- Status uses `active`, `queued`, or `archived`
