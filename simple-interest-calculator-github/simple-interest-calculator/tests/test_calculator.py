import unittest
from unittest.mock import patch

from calculator import calculate_simple_interest, calculate_total_amount
from main import should_calculate_again


class TestSimpleInterestCalculator(unittest.TestCase):
    def test_simple_interest(self):
        self.assertAlmostEqual(calculate_simple_interest(1000, 5, 2), 100)

    def test_total_amount(self):
        self.assertAlmostEqual(calculate_total_amount(1000, 100), 1100)

    def test_zero_values(self):
        self.assertEqual(calculate_simple_interest(0, 5, 2), 0)
        self.assertEqual(calculate_simple_interest(1000, 0, 2), 0)

    def test_negative_input_raises_error(self):
        with self.assertRaises(ValueError):
            calculate_simple_interest(-1000, 5, 2)

    def test_text_input_raises_error(self):
        with self.assertRaises(TypeError):
            calculate_simple_interest("1000", 5, 2)

    def test_should_calculate_again_accepts_yes(self):
        with patch("builtins.input", return_value="yes"):
            self.assertTrue(should_calculate_again())

    def test_should_calculate_again_accepts_no(self):
        with patch("builtins.input", return_value="n"):
            self.assertFalse(should_calculate_again())


if __name__ == "__main__":
    unittest.main()
