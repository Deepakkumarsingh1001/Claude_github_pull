import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from cube_of_sum import cube_of_sum


class TestCubeOfSum(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(cube_of_sum(1, 2), 27)

    def test_zero(self):
        self.assertEqual(cube_of_sum(0, 0), 0)

    def test_negative(self):
        self.assertEqual(cube_of_sum(-1, -1), -8)

    def test_floats(self):
        self.assertAlmostEqual(cube_of_sum(0.5, 0.5), 1.0)


if __name__ == "__main__":
    unittest.main()
