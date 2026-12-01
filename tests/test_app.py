import sys
import unittest

sys.path.insert(0, "src")

from app import accrue  # noqa: E402


class TestAccrue(unittest.TestCase):
    def test_accrue(self):
        self.assertEqual(accrue(2), 2)

    def test_accrue_rejects_negative(self):
        with self.assertRaises(ValueError):
            accrue(-1)

    def test_accrue_zero(self):
        self.assertEqual(accrue(0), 0)


if __name__ == "__main__":
    unittest.main()
