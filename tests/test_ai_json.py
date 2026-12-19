# test_ai_json.py - tests for the AI JSON checks in ai_json.py.
import sys
import unittest
from pathlib import Path

# make the src folder importable
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from ai_json import find_risky_replies, validate_ai_json

VALID_IDS = {"C001", "C002"}
REPLY = "We are sorry about this problem and we will look into it for you."


def make_data():
    """A small correct structure. Tests break one part of it."""
    return {
        "complaints": [
            {"customer_id": "C001", "expectation": "refund", "suggested_response": REPLY},
            {"customer_id": "C002", "expectation": "fix", "suggested_response": REPLY},
        ],
        "recurring_concerns": [
            {"concern": "Payment problems", "customer_ids": ["C001", "C002"]}
        ],
        "improvement_areas": ["Payment management"],
        "recommendations": ["Check payments"],
    }


class TestValidateAiJson(unittest.TestCase):
    def test_correct_structure_has_no_problems(self):
        self.assertEqual(validate_ai_json(make_data(), VALID_IDS), [])

    def test_missing_key_is_reported(self):
        data = make_data()
        del data["recommendations"]
        problems = validate_ai_json(data, VALID_IDS)
        self.assertIn("missing key: recommendations", problems)

    def test_unknown_id_is_reported(self):
        data = make_data()
        data["complaints"][0]["customer_id"] = "C999"
        problems = validate_ai_json(data, VALID_IDS)
        self.assertIn("unknown ID: C999", problems)

    def test_bad_expectation_is_reported(self):
        data = make_data()
        data["complaints"][0]["expectation"] = "money"
        problems = validate_ai_json(data, VALID_IDS)
        self.assertTrue(any("expectation not allowed" in p for p in problems))

    def test_empty_reply_is_reported(self):
        data = make_data()
        data["complaints"][0]["suggested_response"] = ""
        problems = validate_ai_json(data, VALID_IDS)
        self.assertTrue(any("is empty" in p for p in problems))

    def test_one_id_concern_is_reported(self):
        data = make_data()
        data["recurring_concerns"][0]["customer_ids"] = ["C001"]
        problems = validate_ai_json(data, VALID_IDS)
        self.assertTrue(any("needs 2" in p for p in problems))

    def test_missing_complaint_is_reported(self):
        data = make_data()
        data["complaints"].pop()
        problems = validate_ai_json(data, VALID_IDS)
        self.assertIn("missing complaint: C002", problems)


class TestRiskyReplies(unittest.TestCase):
    def test_risky_phrase_gives_a_warning(self):
        data = make_data()
        data["complaints"][0]["suggested_response"] = "You will get a full refund soon."
        warnings = find_risky_replies(data)
        self.assertEqual(len(warnings), 1)
        self.assertIn("full refund", warnings[0])

    def test_safe_reply_gives_no_warning(self):
        self.assertEqual(find_risky_replies(make_data()), [])


if __name__ == "__main__":
    unittest.main()
