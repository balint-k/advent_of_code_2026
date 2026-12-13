
from src.day11 import solveFirst, solveSecond

import unittest


class TestSolution(unittest.TestCase):
    def test_first_example1(self):
        self.assertEqual(solveFirst("obbvb"), 16)

    def test_second_example1(self):
        self.assertEqual(solveSecond("rybryb"), 32)


if __name__ == '__main__':
    unittest.main()
