
import numpy as np


def findAllUnique(instructions: list) -> list[str]:
    variables = []

    def check(variable: str):
        if variable not in variables:
            variables.append(variable)

    for instruction in instructions:
        check(instruction.split(" ")[0])
        if " at " not in instruction:
            check(instruction.split(" ")[-1])
            if "between" in instruction:
                check(instruction.split(" ")[-3])

    return variables


def createEquation(instructions: list, variables: list) -> np.ndarray:
    "ax = b"
    a = np.zeros((len(instructions), len(variables)))
    b = np.zeros((len(instructions), 2))
    for row in range(len(instructions)):
        instruction = instructions[row]
        if " at " in instruction:
            variable = instruction.split(" ")[0]
            a[row][variables.index(variable)] = 1
            coordinates = instruction.split(" ")[-1]
            b[row][0] = int(coordinates.split(',')[0])
            b[row][1] = int(coordinates.split(',')[1])
        elif "from" in instruction:
            variable1 = instruction.split(" ")[0]
            variable2 = instruction.split(" ")[-1]
            a[row][variables.index(variable1)] = 1
            a[row][variables.index(variable2)] = -1
            coordinates = instruction.split(" ")[2]
            b[row][0] = int(coordinates.split(',')[0])
            b[row][1] = int(coordinates.split(',')[1])
        elif "between" in instruction:
            variable1 = instruction.split(" ")[0]
            variable2 = instruction.split(" ")[-1]
            variable3 = instruction.split(" ")[-3]
            a[row][variables.index(variable1)] = 2
            a[row][variables.index(variable2)] = -1
            a[row][variables.index(variable3)] = -1

    x, residuals, rank, s = np.linalg.lstsq(a, b, rcond=None)

    return x


def solveFirst(inputs: str) -> list:
    instructions = inputs.splitlines()
    variables = findAllUnique(instructions)
    solution = createEquation(instructions, variables)
    return solution[variables.index("SHOVEL")]


def solveSecond(inputs: str) -> list:
    instructions = inputs.splitlines()
    variables = findAllUnique(instructions)
    solution = createEquation(instructions, variables)
    return solution[variables.index("X")]
