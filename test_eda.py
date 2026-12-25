from unittest import TestCase
from eda import describe, pareto, boxplot


class EdaTests(TestCase):
    def test_manual(self):
        stats = describe([1, 2, 2, 3, 7])
        self.assertEqual(stats["frequency"], {1: 1, 2: 2, 3: 1, 7: 1})
        self.assertEqual(stats["mean"], 3)
        self.assertEqual(stats["median"], 2)
        self.assertAlmostEqual(stats["stdev"], (22 / 4) ** 0.5)
        self.assertEqual(stats["box"], [1, 2, 2, 3, 3])
        self.assertEqual(stats["outliers"], [7])
        self.assertIn("<circle", boxplot([1, 2, 2, 3, 7]))
        self.assertEqual(pareto({"A": 1, "B": 3}), [("B", 3, .75), ("A", 1, 1)])
