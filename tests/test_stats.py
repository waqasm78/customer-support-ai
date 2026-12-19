# test_stats.py - tests for counts and averages in stats.py.
import sys
import unittest
from pathlib import Path

# make the src folder importable
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from stats import average, count_by, most_common, percentage


class TestCounts(unittest.TestCase):
    def test_count_by_total_equals_number_of_records(self):
        records = [
            {"query_category": "Payment Issue"},
            {"query_category": "Payment Issue"},
            {"query_category": "Delivery Delay"},
        ]
        counts = count_by(records, "query_category")
        self.assertEqual(sum(counts.values()), len(records))
        self.assertEqual(counts["Payment Issue"], 2)

    def test_most_common_returns_one_name(self):
        self.assertEqual(most_common({"A": 3, "B": 1}), ["A"])

    def test_most_common_handles_a_tie(self):
        self.assertEqual(sorted(most_common({"A": 2, "B": 2, "C": 1})), ["A", "B"])

    def test_most_common_empty_gives_empty_list(self):
        self.assertEqual(most_common({}), [])


class TestAverageAndPercentage(unittest.TestCase):
    def test_average_of_empty_list_is_zero(self):
        self.assertEqual(average([]), 0.0)

    def test_average_of_known_numbers(self):
        self.assertEqual(average([2, 4, 6]), 4.0)

    def test_average_is_a_float(self):
        self.assertIsInstance(average([1, 2]), float)

    def test_percentage_rounds_to_one_decimal(self):
        self.assertEqual(percentage(1, 3), 33.3)

    def test_percentage_of_zero_total_is_zero(self):
        self.assertEqual(percentage(5, 0), 0.0)


if __name__ == "__main__":
    unittest.main()
