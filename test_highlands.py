import unittest
from pos_logic import add_to_order, calculate_total, InvalidQuantityError

class TestHighlandsPOS(unittest.TestCase):
    def test_calculate_total(self):
        mock_order = [{'price': 35000, 'quantity': 2}, {'price': 55000, 'quantity': 1}]
        self.assertEqual(calculate_total(mock_order), 125000)

    def test_invalid_quantity(self):
        order = []
        with self.assertRaises(InvalidQuantityError):
            add_to_order("P1", "-1", order)

unittest.main()