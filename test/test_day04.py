
from src.day04 import getInstructionCount

import unittest


class TestSolution(unittest.TestCase):
    def test_getInstructionCount(self):
        self.assertEqual(getInstructionCount("rgbrgbrgbr"), 3)
        self.assertEqual(getInstructionCount("?rv"), 2)
        self.assertEqual(getInstructionCount("o??v???y"), 5)
        self.assertEqual(getInstructionCount("??bg?v??"), 4)
        self.assertEqual(getInstructionCount("??b?????"), 1)
        self.assertEqual(getInstructionCount("???"), 1)
        self.assertEqual(getInstructionCount("rrr"), 1)


if __name__ == '__main__':
    unittest.main()
