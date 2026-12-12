

def getInstructionCount(input: str) -> int:
    for window in range(1, len(input) + 1):
        ok = True
        for start in range(window):

            char = ""
            for id in range(start, len(input), window):
                if input[id] == "?":
                    continue
                if char != "" and input[id] != char:
                    ok = False
                    break
                else:
                    char = input[id]

            if not ok:
                break

        if ok:
            break
    return window


def solveFirst(inputs: str) -> int:
    steps = 0
    for barcode in inputs.splitlines():
        steps += getInstructionCount(barcode)
    return steps


def solveSecond(inputs: str) -> int:
    return getInstructionCount(inputs.replace("\n", ""))
