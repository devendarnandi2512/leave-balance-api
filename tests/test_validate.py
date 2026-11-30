import sys
import unittest

sys.path.insert(0, 'src')
from app import accrue
from validate import ok


class T(unittest.TestCase):
    def test_negative(self):
        with self.assertRaises(ValueError):
            accrue(-1)

    def test_ok(self):
        self.assertTrue(ok(1))
