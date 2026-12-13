
from src.day09 import solveFirst, solveSecond, loadPCB, findComponents

import unittest


class TestSolution(unittest.TestCase):
    def test_loadPCB(self):
        with open("test/test_inputs/day09_01.txt", "r") as f:
            input = f.read()
        self.assertEqual(
            loadPCB(input),
            [
                ['#', '#', '#', '#', '#'],
                ['#', 'F', '-', '7', '#'],
                ['#', '|', '#', '|', '#'],
                ['#', 'L', '-', 'J', '#'],
                ['#', '#', '#', '#', '#']
            ]
        )

    def test_first_findComponents(self):
        with open("test/test_inputs/day09_02.txt", "r") as f:
            input = f.read()
        pcb = loadPCB(input)
        self.assertEqual(
            findComponents(pcb),
            [
                ['#', '#', '#', '#', '#', '#', '#', '#'],
                ['#', 'F', '-', '7', '#', 'F', '7', '#'],
                ['#', 'L', '.', '.', '.', '.', '.', '#'],
                ['#', 'F', '.', '.', 'J', 'F', '.', '#'],
                ['#', 'L', '.', '.', '7', '.', '.', '#'],
                ['#', 'F', '.', '.', '.', '.', '.', '#'],
                ['#', 'L', '-', 'J', '#', 'L', 'J', '#'],
                ['#', '#', '#', '#', '#', '#', '#', '#']
            ]
        )

    def test_first_findComponents2(self):
        with open("test/test_inputs/day09_03.txt", "r") as f:
            input = f.read()
        pcb = loadPCB(input)
        self.assertEqual(
            findComponents(pcb),
            [
                ['#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#'],
                ['#', 'F', '7', 'F', '-', '.', '.', '.', '.', '.', '7', '#'],
                ['#', '|', '|', '|', 'F', '.', '.', '|', 'L', '.', '.', '#'],
                ['#', '.', '.', '|', '|', 'F', 'J', 'L', '-', '.', '.', '#'],
                ['#', '.', '.', '.', 'L', 'J', 'F', '-', '.', '.', 'J', '#'],
                ['#', 'L', '.', '.', '7', '#', 'L', '.', '.', '-', '7', '#'],
                ['#', 'F', '.', '.', 'J', 'F', '-', '.', 'F', '7', '|', '#'],
                ['#', '|', 'F', '7', '#', 'L', '.', '.', '|', '|', '|', '#'],
                ['#', '|', '|', '|', 'F', '.', '.', '.', 'J', 'L', 'J', '#'],
                ['#', '|', '|', '|', '|', '.', '.', '-', '-', '-', '7', '#'],
                ['#', 'L', 'J', 'L', 'J', 'L', '-', '-', '-', '-', 'J', '#'],
                ['#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#']
            ]
        )

    def test_solveFirst1(self):
        with open("test/test_inputs/day09_01.txt", "r") as f:
            input = f.read()
        self.assertEqual(solveFirst(input), 50104)

    def test_solveFirst2(self):
        with open("test/test_inputs/day09_03.txt", "r") as f:
            input = f.read()
        self.assertEqual(solveFirst(input), 1853455)

    def test_second_example1(self):
        self.assertEqual(solveSecond("rybryb"), 32)


if __name__ == '__main__':
    unittest.main()
