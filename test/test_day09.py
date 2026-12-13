
from src.day09 import solveFirst, solveSecond, loadPCB

import unittest


class TestSolution(unittest.TestCase):
    def test_loadPCB(self):
        with open("test/test_inputs/day09_01.txt", "r") as f:
            input = f.read()
        self.assertEqual(loadPCB(input), ['#####', '#F-7#', '#|#|#', '#L-J#', '#####'])

    def test_first_example1(self):
        with open("test/test_inputs/day09_01.txt", "r") as f:
            input = f.read()
        self.assertEqual(solveFirst(input), 16)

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
