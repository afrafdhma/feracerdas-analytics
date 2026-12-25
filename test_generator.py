import unittest
from collections import Counter
from generate_orders import generate


class GeneratorTests(unittest.TestCase):
    def test_reproducible_seasonal_year(self):
        rows = list(generate(17))
        self.assertEqual(rows, list(generate(17)))
        self.assertNotEqual(rows[0], next(generate(19)))
        months = Counter(row["date"][5:7] for row in rows)
        self.assertEqual(len(months), 12)
        self.assertGreater(months["12"], months["01"])
