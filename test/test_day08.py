
from src.day08 import solveFirst, solveSecond, loadParameters

import unittest


class TestSolution(unittest.TestCase):
    def test_loadParameters(self):
        with open("test/test_inputs/day08.txt", "r") as f:
            input = f.read()
        self.assertEqual(loadParameters(input)["Seed"], "abcde")
        self.assertEqual(loadParameters(input)["Start"], 60)
        self.assertEqual(loadParameters(input)["Lenght"], 8)

    def test_first_example1(self):
        with open("test/test_inputs/day08.txt", "r") as f:
            input = f.read()
        self.assertEqual(solveFirst(input), "dceacbed")

    def test_second_example1(self):
        with open("test/test_inputs/day08.txt", "r") as f:
            input = f.read()
        self.assertEqual(solveSecond(input), "edebcaac")


if __name__ == '__main__':
    unittest.main()
