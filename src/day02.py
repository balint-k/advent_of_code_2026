pattern = "roygbv"


def calcDistance(startline: str, finish: str) -> int:
    start = False
    count = 0
    for element in pattern + pattern:
        if start:
            count += 1
            if element == finish:
                break
        elif element == startline:
            start = True
    return count


def generateLUT() -> dict:
    table = {}
    for element in pattern:
        table[element] = {}
        for target in pattern:
            table[element][target] = calcDistance(element, target)
    return table


lookUpTable = generateLUT()


def solveFirst(inputs: str) -> int:
    data = "r" + inputs

    value = 0
    for i in range(len(data) - 1):
        value += lookUpTable[data[i]][data[i + 1]]

    return value


def solveSecond(inputs: str) -> int:
    data = inputs

    table = {}
    for element in data:
        if element not in table:
            table[element] = 1
        else:
            table[element] += 1

    data = ""
    for element in pattern[0] + pattern[::-1][:-1]:
        if element in table:
            for i in range(table[element]):
                data += element

    return solveFirst(data)
