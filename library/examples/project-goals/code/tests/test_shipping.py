import unittest
from shipping import total_shipping

class ShippingTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(total_shipping([{"shipping_fee": 3000, "canceled": False}, {"shipping_fee": 2000, "canceled": False}]), 5000)
    def test_empty(self):
        self.assertEqual(total_shipping([]), 0)
