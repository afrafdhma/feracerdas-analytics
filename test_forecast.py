from unittest import TestCase
from forecast import evaluate, predict


class ForecastTests(TestCase):
    def test_forward_only(self):
        self.assertEqual(evaluate([10, 20, 40], 2)["naive"], (20, 50))
        self.assertEqual(evaluate([10, 20, 0], 2)["naive"], (20, None))
        self.assertEqual(predict([7, 7, 7])["holt"], 7)
