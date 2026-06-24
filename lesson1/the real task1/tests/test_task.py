import unittest
from unittest.mock import patch
from io import StringIO

from task import main


class TestCase(unittest.TestCase):
    @patch("builtins.input", side_effect=["2", "-35", "7", "0"])
    def test_more_positive_than_negative(self, mock_input):
        with patch("sys.stdout", new=StringIO()) as fake_out:
            main()
            self.assertIn("Positive", fake_out.getvalue())

    @patch("builtins.input", side_effect=["-3", "-5", "-10", "0"])
    def test_more_negative_than_positive(self, mock_input):
        with patch("sys.stdout", new=StringIO()) as fake_out:
            main()
            self.assertIn("Negative", fake_out.getvalue())

    @patch("builtins.input", side_effect=["0"])
    def test_no_numbers_entered(self, mock_input):
        with patch("sys.stdout", new=StringIO()) as fake_out:
            main()
            self.assertIn("Equal", fake_out.getvalue())

    @patch("builtins.input", side_effect=["5", "-5", "0"])
    def test_equal_positive_and_negative(self, mock_input):
        with patch("sys.stdout", new=StringIO()) as fake_out:
            main()
            self.assertIn("Equal", fake_out.getvalue())


if __name__ == "__main__":
    unittest.main()