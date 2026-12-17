import unittest

from demo import run, sample, row, stage


class AnalyticsTests(unittest.TestCase):
    def test_engagement(self):
        self.assertEqual(run(1, sample()).splitlines(), [
            "biden\t14\t4\t1\t1\t1",
            "both\t14\t5\t1\t1\t0",
            "trump\t16\t5\t1\t0\t1",
        ])

    def test_states(self):
        result = run(2, sample()).splitlines()
        self.assertEqual(result, [
            "California\t0.5\t0.0\t0.5\t2",
            f"New York\t{1/3}\t{2/3}\t0.0\t3",
            "Texas\t0.0\t0.0\t1.0\t1",
        ])

    def test_missing_coordinates(self):
        self.assertEqual(run(3, sample()).splitlines(), [
            "California\t0.5\t0.0\t0.5\t2", "New York\t0.5\t0.5\t0.0\t2",
        ])

    def test_empty(self):
        for i in (1, 2, 3):
            self.assertEqual(run(i, ""), "")

    def test_non_matches(self):
        for i in (1, 2, 3):
            self.assertEqual(run(i, row("other")), "")

    def test_hour_boundaries(self):
        for i in (2, 3):
            data = "".join(row("TRUMP", hour=h) for h in (8, 9, 17, 18))
            self.assertEqual(run(i, data), "New York\t0.0\t0.0\t1.0\t2\n")

    def test_bad_rows(self):
        for i in (1, 2, 3):
            self.assertEqual(run(i, '\nshort,row\n"open quote\n'), "")
        self.assertEqual(run(1, row("Trump", likes="nan")), "")

    def test_order_independence(self):
        reversed_data = "".join(reversed(sample().splitlines(True)))
        for i in (1, 2, 3):
            self.assertEqual(run(i, sample()), run(i, reversed_data))

    def test_zero_totals(self):
        for i in (2, 3):
            self.assertEqual(stage(i, "red", "New York\t0\t0\t0\n"), "")
