import unittest

from molsearch.scoring import score_record


class ScoreRecordTests(unittest.TestCase):
    def test_score_record_uses_weighted_formula(self) -> None:
        record = {
            "evidence_score": "4",
            "safety_score": "3",
            "manufacturability_score": "2",
        }

        self.assertEqual(score_record(record), 3.1)


if __name__ == "__main__":
    unittest.main()
