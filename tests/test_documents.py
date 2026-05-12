import tempfile
import unittest
from pathlib import Path

from molsearch.documents import search_documents


class DocumentSearchTests(unittest.TestCase):
    def test_search_documents_returns_matching_line(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            target = root / "note.md"
            target.write_text("# Title\nPDBSN comparator note\n", encoding="utf-8")

            results = search_documents("PDBSN", root=root, limit=5)

            self.assertEqual(len(results), 1)
            self.assertEqual(results[0].path, target)
            self.assertEqual(results[0].line_number, 2)


if __name__ == "__main__":
    unittest.main()
