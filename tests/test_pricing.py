import unittest

from widgets.pricing import discount


class DiscountTest(unittest.TestCase):
    def test_rejects_a_percentage_above_100(self) -> None:
        with self.assertRaises(ValueError):
            discount(50.0, 101)

    def test_allows_a_full_discount(self) -> None:
        self.assertEqual(discount(50.0, 100), 0.0)
