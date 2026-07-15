import unittest

from minus import minus


class MinusTest(unittest.TestCase):
    def test_subtracts_two_numbers(self):
        self.assertEqual(minus(5, 3), 2)


if __name__ == "__main__":
    unittest.main()
