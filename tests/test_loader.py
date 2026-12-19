# test_loader.py - tests for validation and cleaning in loader.py.
import sys
import unittest
from pathlib import Path

# make the src folder importable
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from loader import add_fields, clean_text, validate_record


def make_row(**changes):
    """A small made-up valid row. Pass keyword arguments to break one field."""
    row = {
        "customer_id": "C001",
        "customer_name": "Test Person",
        "query_category": "Payment Issue",
        "complaint_priority": "High",
        "complaint_text": "I was charged twice for the same order.",
    }
    row.update(changes)
    return row


class TestValidateRecord(unittest.TestCase):
    def test_valid_record_passes(self):
        ok, reason = validate_record(make_row(), set())
        self.assertTrue(ok)
        self.assertEqual(reason, "")

    def test_empty_name_fails(self):
        ok, reason = validate_record(make_row(customer_name=""), set())
        self.assertFalse(ok)
        self.assertIn("empty field", reason)

    def test_invalid_category_fails(self):
        ok, reason = validate_record(make_row(query_category="Billing"), set())
        self.assertFalse(ok)
        self.assertIn("invalid category", reason)

    def test_invalid_priority_fails(self):
        ok, reason = validate_record(make_row(complaint_priority="Urgent"), set())
        self.assertFalse(ok)
        self.assertIn("invalid priority", reason)

    def test_duplicate_id_fails(self):
        ok, reason = validate_record(make_row(), {"C001"})
        self.assertFalse(ok)
        self.assertIn("duplicate ID", reason)

    def test_short_text_fails(self):
        ok, reason = validate_record(make_row(complaint_text="Too short"), set())
        self.assertFalse(ok)
        self.assertIn("20-400", reason)

    def test_missing_column_fails(self):
        row = make_row()
        del row["customer_name"]
        ok, reason = validate_record(row, set())
        self.assertFalse(ok)
        self.assertIn("missing column", reason)


class TestCleanText(unittest.TestCase):
    def test_clean_text_lowercases_trims_and_removes_punctuation(self):
        self.assertEqual(clean_text("  I was CHARGED   twice!! "), "i was charged twice")

    def test_clean_text_does_not_change_original(self):
        original = "  RUDE   agent.  "
        clean_text(original)
        self.assertEqual(original, "  RUDE   agent.  ")


class TestAddFields(unittest.TestCase):
    def test_add_fields_gives_integers(self):
        record = add_fields(make_row())
        self.assertIsInstance(record["priority_score"], int)
        self.assertIsInstance(record["word_count"], int)
        self.assertEqual(record["priority_score"], 3)  # High = 3
        self.assertEqual(record["word_count"], 8)


if __name__ == "__main__":
    unittest.main()
