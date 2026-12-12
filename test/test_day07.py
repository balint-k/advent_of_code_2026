
from src.day07 import solveFirst, findAllUnique

import unittest


class TestSolution(unittest.TestCase):
    def test_calcDistance(self):
        with open("test/test_inputs/day07.txt", "r") as f:
            input = f.read()

        self.assertEqual(len(findAllUnique(input.splitlines())), 9)

    def test_first_example1(self):
        with open("test/test_inputs/day07.txt", "r") as f:
            input = f.read()
        self.assertEqual(int(solveFirst(input)[0]), 10185)
        self.assertEqual(int(solveFirst(input)[1]), 13797)


if __name__ == '__main__':
    unittest.main()
