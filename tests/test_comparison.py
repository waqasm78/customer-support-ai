# test_comparison.py - tests for the ChatGPT CSV checks and agreement.
import sys
import unittest
from pathlib import Path

# make the src folder importable
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from comparison import agreement, validate_ai_row

VALID_IDS = {"C001", "C002"}


def make_ai_row(**changes):
    row = {
        "customer_id": "C001",
        "ai_category": "Payment Issue",
        "ai_urgency": "High",
        "ai_reason": "Charged twice",
    }
    row.update(changes)
    return row


class TestValidateAiRow(unittest.TestCase):
    def test_good_row_passes(self):
        ok, _ = validate_ai_row(make_ai_row(), VALID_IDS, set())
        self.assertTrue(ok)

    def test_unknown_id_is_rejected(self):
        ok, reason = validate_ai_row(make_ai_row(customer_id="C999"), VALID_IDS, set())
        self.assertFalse(ok)
        self.assertIn("unknown ID", reason)

    def test_duplicate_id_is_rejected(self):
        ok, reason = validate_ai_row(make_ai_row(), VALID_IDS, {"C001"})
        self.assertFalse(ok)
        self.assertIn("duplicate ID", reason)

    def test_invalid_category_is_rejected(self):
        ok, reason = validate_ai_row(make_ai_row(ai_category="Billing"), VALID_IDS, set())
        self.assertFalse(ok)
        self.assertIn("invalid category", reason)

    def test_invalid_urgency_is_rejected(self):
        ok, reason = validate_ai_row(make_ai_row(ai_urgency="Critical"), VALID_IDS, set())
        self.assertFalse(ok)
        self.assertIn("invalid urgency", reason)

    def test_capitals_and_spaces_are_ignored(self):
        row = make_ai_row(customer_id=" C001 ", ai_category=" payment issue ", ai_urgency="HIGH")
        ok, _ = validate_ai_row(row, VALID_IDS, set())
        self.assertTrue(ok)


class TestAgreement(unittest.TestCase):
    def test_all_yes_is_100(self):
        rows = [{"m": "yes"}, {"m": "yes"}]
        self.assertEqual(agreement(rows, "m"), 100.0)

    def test_all_no_is_0(self):
        rows = [{"m": "no"}, {"m": "no"}]
        self.assertEqual(agreement(rows, "m"), 0.0)

    def test_mixed_list_gives_right_percentage(self):
        rows = [{"m": "yes"}, {"m": "no"}, {"m": "yes"}, {"m": "yes"}]
        self.assertEqual(agreement(rows, "m"), 75.0)

    def test_n_a_rows_are_left_out(self):
        rows = [{"m": "yes"}, {"m": "n/a"}]
        self.assertEqual(agreement(rows, "m"), 100.0)


if __name__ == "__main__":
    unittest.main()
