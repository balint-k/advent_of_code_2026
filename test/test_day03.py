
from src.day03 import solveFirst, solveSecond

import unittest


class TestSolution(unittest.TestCase):
    def test_first_example1(self):
        inputs = [
            """#...#
               .....
               .....
               .....
               #...#""",
            """.#..#
               .....
               .....
               .#..#
               .....""",
            """.....
               .....
               .##..
               .##..
               .....""",
            """#.###
               .##.#
               ##.##
               .#.#.
               .##.#""",

        ]
        for input in inputs:
            self.assertEqual(
                solveFirst(input.replace(" ", "")),
                second=1
            )

    def test_first_example2(self):
        inputs = [
            """#..#
               .##.
               .##.
               #..#
               """,
            """#...#
               .....
               ..#.#
               .....
               #.#.#""",
            """#...#..
               .......
               ..#...#
               .......
               #...#..
               .......
               ..#...#""",
            """.##..
               .##.#
               .....
               #.##.
               ..##.""",

        ]
        for input in inputs:
            self.assertEqual(
                solveFirst(input.replace(" ", "")),
                second=2
            )

    def test_first_example3(self):
        input = """#.#.#
                   .....
                   #.#.#
                   .....
                   #.#.#"""

        self.assertEqual(
            solveFirst(input.replace(" ", "")),
            second=5
        )

    def test_first_example4(self):
        input = """#####
                   #####
                   #####
                   #####
                   #####"""

        self.assertEqual(
            solveFirst(input.replace(" ", "")),
            second=30
        )

    def test_second_example1(self):
        inputs = [
            """#...#
               .....
               .....
               .....
               #...#""",
            """.#...
               ....#
               .....
               #....
               ...#.""",
            """..#..
               .....
               #...#
               .....
               ..#..""",
            """....#..
               .......
               #......
               .......
               ......#
               .......
               ..#....""",

        ]
        for input in inputs:
            self.assertEqual(
                solveSecond(input.replace(" ", "")),
                second=1
            )

    def test_second_example2(self):
        inputs = [
            """#..#..#
               .......
               .......
               #..#..#
               .......
               .......
               #..#..#""",
            """..#....
               ....#..
               .#....#
               ...#...
               #....#.
               ..#....
               ....#..
               """
        ]
        for input in inputs:
            self.assertEqual(
                solveSecond(input.replace(" ", "")),
                second=6
            )

    def test_second_example3(self):
        input = """#.###
                   .##.#
                   ##.##
                   .#.#.
                   .##.#"""

        self.assertEqual(
            solveSecond(input.replace(" ", "")),
            second=5
        )

    def test_second_example4(self):
        input = """#######
                   #######
                   #######
                   #######
                   #######
                   #######
                   #######"""

        self.assertEqual(
            solveSecond(input.replace(" ", "")),
            second=196
        )


if __name__ == '__main__':
    unittest.main()
