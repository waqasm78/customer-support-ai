# test_classifier.py - tests for the rules in classifier.py.
import sys
import unittest
from pathlib import Path

# make the src folder importable
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from classifier import classify_category, classify_priority, is_urgent


class TestClassifyCategory(unittest.TestCase):
    def test_clear_payment_sentence(self):
        text = "i was charged twice and want my refund"
        self.assertEqual(classify_category(text), "Payment Issue")

    def test_tie_gives_needs_review(self):
        # refund = 1 Payment match, delivery = 1 Delivery match
        text = "i want a refund for my delivery please"
        self.assertEqual(classify_category(text), "Needs Review")

    def test_no_keywords_gives_needs_review(self):
        text = "hello i have a question about something else entirely"
        self.assertEqual(classify_category(text), "Needs Review")


class TestClassifyPriority(unittest.TestCase):
    def test_high_word_gives_high(self):
        self.assertEqual(classify_priority("i need this fixed immediately"), "High")

    def test_moderate_word_gives_moderate(self):
        self.assertEqual(classify_priority("my parcel is late"), "Moderate")

    def test_no_word_gives_low(self):
        self.assertEqual(classify_priority("thank you for the help today"), "Low")


class TestIsUrgent(unittest.TestCase):
    def test_assigned_high_is_urgent(self):
        record = {"complaint_priority": "High", "clean_text": "hello there"}
        self.assertTrue(is_urgent(record))

    def test_urgent_word_is_urgent(self):
        record = {"complaint_priority": "Low", "clean_text": "this is urgent"}
        self.assertTrue(is_urgent(record))

    def test_low_without_urgent_word_is_not_urgent(self):
        record = {"complaint_priority": "Low", "clean_text": "a small question"}
        self.assertFalse(is_urgent(record))


if __name__ == "__main__":
    unittest.main()
