import tempfile
import unittest
from pathlib import Path

from molsearch.lab import init_lab_case, load_lab_agent_roles, load_lab_workflow_steps


class VirtualLabTests(unittest.TestCase):
    def test_lab_registries_are_loaded(self) -> None:
        roles = load_lab_agent_roles()
        workflow = load_lab_workflow_steps()

        self.assertTrue(any(role["agent_id"] == "LAB-002" for role in roles))
        self.assertTrue(any(step["step_id"] == "STEP-005" for step in workflow))

    def test_init_lab_case_creates_expected_files(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_root = Path(temp_dir)
            case_dir, artifacts = init_lab_case(
                case_id="CASE-001",
                title="PDBSN analytical question",
                program="peptides",
                question="Какие источники и какие RUO аналитические шаги нужны для проверки идентичности?",
                output_root=output_root,
            )

            self.assertTrue(case_dir.exists())
            self.assertEqual(len(artifacts), 6)

            intake = case_dir / "00-INTAKE-RU.md"
            report = case_dir / "02-TECHNICAL-REPORT-RU.md"
            handoff = case_dir / "04-AGENT-HANDOFF-RU.md"

            self.assertTrue(intake.exists())
            self.assertTrue(report.exists())
            self.assertTrue(handoff.exists())

            self.assertIn("CASE-001", intake.read_text(encoding="utf-8"))
            self.assertIn("PDBSN analytical question", report.read_text(encoding="utf-8"))
            self.assertIn("peptides", handoff.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
