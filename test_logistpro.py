"""Тесты."""

import unittest
from LogistPro2024 import calc_delivery, calculate, format_result


class TestExamples(unittest.TestCase):
    def test_seven(self):
        cases = [
            ({"distance": 5, "weight": 0.5, "type": "standard"}, 300.00),
            ({"distance": 25, "weight": 3, "type": "express"}, 675.00),
            ({"distance": 150, "weight": 25, "type": "same_day",
              "fragile": True, "value": 10000}, 2850.00),
            ({"distance": 10, "weight": 1, "type": "standard"}, 300.00),
            ({"distance": 50, "weight": 5, "type": "standard"}, 450.00),
            ({"distance": 100, "weight": 20, "type": "standard"}, 800.00),
            ({"distance": 0, "weight": 0, "type": "standard"}, 300.00),
        ]
        for order, expected in cases:
            self.assertEqual(calc_delivery(order), expected)


class TestBorders(unittest.TestCase):
    def test_distance(self):
        self.assertEqual(calc_delivery({"distance": 10, "weight": 0}), 300.0)
        self.assertEqual(calc_delivery({"distance": 10.1, "weight": 0}), 350.0)

    def test_weight(self):
        self.assertEqual(calc_delivery({"distance": 50, "weight": 5}), 450.0)
        self.assertEqual(calc_delivery({"distance": 50, "weight": 5.1}), 650.0)


class TestOther(unittest.TestCase):
    def test_fragile_insurance(self):
        order = {"distance": 50, "weight": 5, "fragile": True, "value": 10000}
        self.assertEqual(calc_delivery(order), 700.0)

    def test_min_and_unknown(self):
        self.assertEqual(calc_delivery({"distance": 1, "weight": 0}), 300.0)
        self.assertEqual(
            calc_delivery({"distance": 50, "weight": 5, "type": "курьер"}),
            450.0,
        )

    def test_invalid(self):
        self.assertIsNone(calc_delivery(None))
        self.assertIsNone(calc_delivery({"distance": -1, "weight": 1}))

    def test_compat(self):
        self.assertEqual(calculate({"distance": 50, "weight": 5}), 450.0)
        self.assertEqual(format_result(450.0), "450.0 rub")
        self.assertEqual(format_result(None), "error: invalid input")


if __name__ == "__main__":
    unittest.main()