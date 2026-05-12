param(
    [ValidateSet("summary", "list", "search", "top", "docs", "tasks", "samples", "comparators", "sources", "regulatory")]
    [string]$Command = "list",
    [string]$Query = "",
    [int]$Limit = 10
)

$repoRoot = Split-Path -Parent $PSScriptRoot
$env:PYTHONPATH = Join-Path $repoRoot "src"

if ($Command -eq "search") {
    python -m molsearch.cli search --query $Query
} elseif ($Command -eq "docs") {
    python -m molsearch.cli docs --query $Query --limit $Limit
} elseif ($Command -eq "top") {
    python -m molsearch.cli top --limit $Limit
} elseif ($Command -eq "summary") {
    python -m molsearch.cli summary
} elseif ($Command -eq "tasks") {
    python -m molsearch.cli tasks
} elseif ($Command -eq "samples") {
    python -m molsearch.cli samples
} elseif ($Command -eq "comparators") {
    python -m molsearch.cli comparators
} elseif ($Command -eq "sources") {
    python -m molsearch.cli sources --query $Query
} elseif ($Command -eq "regulatory") {
    python -m molsearch.cli regulatory
} else {
    python -m molsearch.cli list
}
