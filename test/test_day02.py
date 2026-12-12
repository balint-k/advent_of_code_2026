
from src.day02 import solveFirst, solveSecond, calcDistance, pattern

import unittest


class TestSolution(unittest.TestCase):
    def test_calcDistance(self):
        self.assertEqual(calcDistance(pattern[0], pattern[-1]), len(pattern)-1)

    def test_first_example1(self):
        self.assertEqual(solveFirst("obbvb"), 16)

    def test_first_example2(self):
        self.assertEqual(solveFirst("roygbv"), 11)

    def test_first_example3(self):
        self.assertEqual(solveFirst("vbgyor"), 30)

    def test_first_example4(self):
        self.assertEqual(solveFirst("vvvvvv"), 35)

    def test_second_example1(self):
        self.assertEqual(solveSecond("rybryb"), 32)

    def test_second_example2(self):
        self.assertEqual(solveSecond("vrvbvg"), 33)

    def test_second_example3(self):
        self.assertEqual(solveSecond("groovyyoyo"), 55)

    def test_second_example4(self):
        self.assertEqual(solveSecond("roygbvroygbvroygbv"), 103)


if __name__ == '__main__':
    unittest.main()
