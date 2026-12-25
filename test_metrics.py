import unittest
from metrics import status_counts


class StatusTests(unittest.TestCase):
    def test_count(self):
        self.assertEqual(status_counts([{"status": "baru"}] * 2), {"baru": 2})
