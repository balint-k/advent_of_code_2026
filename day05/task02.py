
from task01 import micro, combination, decodeAction
import sys
sys.setrecursionlimit(1000000000)

values = []


class Element:
    def __init__(self, value: int):
        self.value = value
        self.elements = self.getElements()

    def getElements(self) -> list:
        elements = []

        for i in range(combination):
            micro.value = self.value
            decodeAction(i)

            print(micro.value, i, self.value)
            if micro.value < 10000 and micro.value != self.value and micro.value not in values:
                values.append(micro.value)
                elements.append(Element(micro.value))

        return elements


Element(0)

print(sum(values))
