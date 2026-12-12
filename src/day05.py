
import sys
sys.setrecursionlimit(1000000000)


def decodeButton(value: int, button: str) -> int:
    if "oct" in button:
        return int(str(oct(value)[2:]))

    if "bksp" in button:
        string = str(value)
        if len(string) > 1:
            return int(string[:-1])
        else:
            return 0

    number = int(button[-2])

    if "*" in button:
        return value * number

    if "/" in button:
        return value // number

    if "->" in button:
        A = int(button[1])
        B = int(button[-2])
        return int(str(value).replace(str(A), str(B)))

    return value * 10 + number


class Element:
    buttons = []
    values = []
    reached = []

    @classmethod
    def setButtons(cls, buttons: list) -> None:
        cls.buttons = buttons

    @classmethod
    def setStopFunction(cls, function) -> None:
        cls.stop = function

    def __init__(self, value: int, button: str, depth: int = 0):
        self.value = decodeButton(value, button)
        self.depth = depth + 1
        self.childs = []
        if not self.stop():
            for nextButton in self.buttons:
                self.childs.append(
                    Element(self.value, nextButton, self.depth)
                )
        if self.value not in self.values:
            self.values.append(self.value)


def solveFirst(inputs: str) -> int:
    buttons = inputs.split(" ")

    def stop(element: Element) -> bool:
        if element.depth == 3:
            return True
        else:
            return False

    Element.setButtons(buttons)
    Element.setStopFunction(stop)

    for button in buttons:
        Element(0, button)

    sum = 0
    for value in Element.values:
        sum += value

    return sum


def solveSecond(inputs: str) -> int:
    buttons = inputs.split(" ")

    def stop(element: Element) -> bool:
        if element.value > 9999 or element.value in element.reached:
            return True
        else:
            element.reached.append(element.value)
            return False

    Element.setButtons(buttons)
    Element.setStopFunction(stop)

    for button in buttons:
        Element(0, button)

    sum = 0
    for value in Element.values:
        if value < 10000:
            sum += value

    return sum
