

from src.day01 import solveFirst, solveSecond

import unittest


class TestSolution(unittest.TestCase):

    def test_first_example(self):
        with open("test/test_inputs/day01.txt", "r") as f:
            inputs = f.read()

        solution = solveFirst(inputs)
        self.assertEqual(solution, 186276)

    def test_second_example(self):
        with open("test/test_inputs/day01.txt", "r") as f:
            inputs = f.read()

        solution = solveSecond(inputs)
        self.assertEqual(solution, 193050)


if __name__ == '__main__':
    unittest.main()
