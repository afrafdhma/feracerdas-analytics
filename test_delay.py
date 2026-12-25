from unittest import TestCase
from delay import fit, features, evaluate


class DelayTests(TestCase):
    def test_no_post_delivery_features(self):
        row = {"city": "Malang", "units": 8}
        self.assertEqual(features(row), features(dict(row, actual_minutes=999, late=True)))
        train = [(row, True)] * 3
        self.assertEqual(fit(train)[features(row)], .8)
        self.assertEqual(evaluate(train, [(row, True), (row, False)]), (1, 1, 0))
