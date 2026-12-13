

def loadPCB(inputs: str) -> list:
    map = []

    for line in inputs.splitlines():
        map.append(
            "#" + line + "#"
        )

    row = "#" * (len(map[0]))
    return [row] + map + [row]


def findComponents(pcb: list) -> list:

    return pcb


def solveFirst(inputs: str) -> int:
    pcb = loadPCB(inputs)
    from pprint import pprint
    pprint(pcb)
    return 0


def solveSecond(inputs: str) -> int:
    return 0
