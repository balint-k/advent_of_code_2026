
from src.day05 import solveFirst, solveSecond, decodeButton

import unittest


class TestSolution(unittest.TestCase):
    def test_decodeButton(self):
        self.assertEqual(decodeButton(0, "[3]"), 3)
        self.assertEqual(decodeButton(3, "[*3]"), 9)
        self.assertEqual(decodeButton(3, "[/3]"), 1)
        self.assertEqual(decodeButton(303, "[3->4]"), 404)
        self.assertEqual(decodeButton(99, "[/2]"), 49)

    def test_first_example1(self):
        with open("test/test_inputs/day05.txt", "r") as f:
            input = f.read()
        self.assertEqual(solveFirst(input), 4268)

    def test_second_example1(self):
        with open("test/test_inputs/day05.txt", "r") as f:
            input = f.read()
        self.assertEqual(solveSecond(input), 35332647)


if __name__ == '__main__':
    unittest.main()
