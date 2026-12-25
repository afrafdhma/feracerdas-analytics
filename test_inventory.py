from unittest import TestCase
from inventory import per_product


class InventoryTests(TestCase):
    def test_two_products(self):
        result = per_product({"A": [1, 2, 3], "B": [0, 0]}, lead_days=4,
                             order_cost=1, annual_holding_cost=10, z=1)
        self.assertEqual(result["A"], {"safety_stock": 2, "reorder_point": 10, "eoq": 13})
        self.assertEqual(result["B"]["eoq"], 0)
