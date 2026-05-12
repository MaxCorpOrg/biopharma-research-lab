# Data Governance

## Data Zones

- `data/raw` immutable external or primary-source drops
- `data/interim` working transformations
- `data/processed` cleaned outputs for reporting
- `data/registry` authoritative controlled tables

## Naming Rules

- Use lowercase snake case for file names
- Use stable identifiers for molecules and samples
- Keep dates in `YYYY-MM-DD` format

## Minimum Registry Controls

- No duplicate molecule IDs
- No blank owner for active entries
- No active entries without program assignment
- All score fields must be numeric
