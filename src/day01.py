

def listToHash(input: list) -> dict:
    table = {}
    for element in input:
        if element in table:
            table[element] += 1
        else:
            table[element] = 1
    return table


def findMax(table: dict) -> str:
    max = list(table.keys())[0]

    for element in table.keys():
        if table[element] > table[max]:
            max = element
    return max


def findMin(table: dict) -> str:
    min = list(table.keys())[0]

    for element in table.keys():
        if table[element] < table[min]:
            min = element
    return min


def solveFirst(inputs: str) -> int:
    data = inputs.splitlines()
    table = listToHash(data)

    value = 1
    for i in range(3):
        max = findMax(table)
        value *= int(max)
        table.pop(max)

    return value


def solveSecond(inputs: str) -> int:
    data = inputs.splitlines()
    table = listToHash(data)

    value = 1
    for i in range(3):
        min = findMin(table)
        value *= int(min)
        table.pop(min)

    return value
