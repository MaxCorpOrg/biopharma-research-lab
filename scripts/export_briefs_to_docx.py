from __future__ import annotations

from pathlib import Path

from docx import Document


REPO_ROOT = Path(__file__).resolve().parents[1]
EXPORT_DIR = REPO_ROOT / "results" / "reports" / "docx"

FILES_TO_EXPORT = [
    REPO_ROOT / "docs" / "11-lab-briefs" / "outreach" / "pdbsn-ruo-sourcing-package.md",
    REPO_ROOT / "docs" / "11-lab-briefs" / "outreach" / "rfq-pdbsn-custom-peptide-en.md",
    REPO_ROOT / "docs" / "11-lab-briefs" / "outreach" / "rfq-pdbsn-custom-peptide-ru.md",
    REPO_ROOT / "docs" / "11-lab-briefs" / "outreach" / "rfq-lipolong-pdbsn-analysis-en.md",
    REPO_ROOT / "docs" / "11-lab-briefs" / "outreach" / "rfq-lipolong-pdbsn-analysis-ru.md",
    REPO_ROOT / "docs" / "11-lab-briefs" / "outreach" / "vendor-response-checklist.md",
    REPO_ROOT / "docs" / "11-lab-briefs" / "outreach" / "cover-email-bundle.md",
    REPO_ROOT / "docs" / "02-governance" / "regulatory-dossier" / "legal-regulatory-master-file.md",
    REPO_ROOT / "docs" / "02-governance" / "regulatory-dossier" / "madcore-open-legal-pages.md",
    REPO_ROOT / "docs" / "02-governance" / "regulatory-dossier" / "lipolong-open-legal-pages.md",
    REPO_ROOT / "docs" / "12-pdbsn-peptide" / "00-index" / "что-где-лежит.md",
    REPO_ROOT / "docs" / "12-pdbsn-peptide" / "01-charter" / "pdbsn-lipolong-investigation.md",
    REPO_ROOT / "docs" / "12-pdbsn-peptide" / "02-feasibility" / "pdbsn-in-lipolong-feasibility-note.md",
    REPO_ROOT / "docs" / "12-pdbsn-peptide" / "03-vendors" / "china-shortlist.md",
    REPO_ROOT / "docs" / "12-pdbsn-peptide" / "04-briefs" / "tz-pdbsn-reference-standard-order.md",
    REPO_ROOT / "docs" / "12-pdbsn-peptide" / "04-briefs" / "tz-lipolong-pdbsn-analytical-comparison.md",
    REPO_ROOT / "docs" / "12-pdbsn-peptide" / "05-outreach" / "email-to-peptide-vendor-en.md",
    REPO_ROOT / "docs" / "12-pdbsn-peptide" / "05-outreach" / "email-to-analytical-lab-en.md",
    REPO_ROOT / "docs" / "12-pdbsn-peptide" / "05-outreach" / "attachment-checklist.md",
    REPO_ROOT / "docs" / "12-pdbsn-peptide" / "05-outreach" / "контакты-и-кому-писать.md",
    REPO_ROOT / "docs" / "12-pdbsn-peptide" / "05-outreach" / "что-спросить-у-каждого.md",
    REPO_ROOT / "docs" / "12-pdbsn-peptide" / "06-ops" / "первый-запуск-по-шагам.md",
    REPO_ROOT / "docs" / "12-pdbsn-peptide" / "06-ops" / "china-launch-checklist.md",
]


def add_markdown_line(document: Document, line: str) -> None:
    stripped = line.strip()
    if not stripped:
        document.add_paragraph("")
        return
    if stripped.startswith("# "):
        document.add_heading(stripped[2:].strip(), level=1)
        return
    if stripped.startswith("## "):
        document.add_heading(stripped[3:].strip(), level=2)
        return
    if stripped.startswith("- "):
        document.add_paragraph(stripped[2:].strip(), style="List Bullet")
        return
    if stripped[0].isdigit() and ". " in stripped[:4]:
        document.add_paragraph(stripped, style="List Number")
        return
    document.add_paragraph(stripped)


def export_file(path: Path) -> Path:
    document = Document()
    for line in path.read_text(encoding="utf-8").splitlines():
        add_markdown_line(document, line)
    output = EXPORT_DIR / f"{path.stem}.docx"
    document.save(output)
    return output


def main() -> int:
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    for path in FILES_TO_EXPORT:
        export_file(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
