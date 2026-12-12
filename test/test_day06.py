
from src.day06 import solveFirst, solveSecond, manualToConnections

import unittest


class TestSolution(unittest.TestCase):
    def test_manualToConnections(self):
        with open("test/test_inputs/day06.txt", "r") as f:
            input = f.read()
        self.assertEqual(len(manualToConnections(input)), 12)

    def test_first_example1(self):
        with open("test/test_inputs/day06.txt", "r") as f:
            input = f.read()
        self.assertEqual(solveFirst(input), '6')

if __name__ == '__main__':
    unittest.main()
