

blockTop = ["#", "L", "J", "-"]
blockLeft = ["#", "7", "J", "|"]
blockBottom = ["#", "7", "F", "-"]
blockRight = ["#", "L", "F", "|"]
connectTop = ["F", "7", "|"]
connectBottom = ["L", "J", "|"]
connectLeft = ["F", "L", "-"]
connectRight = ["7", "J", "-"]


def loadPCB(inputs: str) -> list:
    map = []

    for line in inputs.splitlines():
        map.append(
            list("#" + line + "#")
        )

    row = ["#" for x in range(len(map[0]))]
    return [row] + map + [row]


def findComponents(pcb: list) -> list:
    found = True
    while found:
        found = False
        for i in range(1, len(pcb) - 1):
            for j in range(1, len(pcb[i]) - 1):
                if pcb[i][j] == ".":
                    top = pcb[i - 1][j]
                    left = pcb[i][j - 1]
                    bottom = pcb[i + 1][j]
                    right = pcb[i][j + 1]
                    if (
                        top in blockTop and
                        left in blockLeft and
                        right not in blockRight and
                        bottom not in blockBottom or
                        right in connectRight and
                        bottom in connectBottom
                    ):
                        pcb[i][j] = "F"
                        found = True
                    if (
                        top in blockTop and
                        left not in blockLeft and
                        right in blockRight and
                        bottom not in blockBottom or
                        left in connectLeft and
                        bottom in connectBottom
                    ):
                        pcb[i][j] = "7"
                        found = True
                    if (
                        top not in blockTop and
                        left not in blockLeft and
                        right in blockRight and
                        bottom in blockBottom or
                        top in connectTop and
                        left in connectLeft
                    ):
                        pcb[i][j] = "J"
                        found = True
                    if (
                        top not in blockTop and
                        left in blockLeft and
                        right not in blockRight and
                        bottom in blockBottom or
                        top in connectTop and
                        right in connectRight
                    ):
                        pcb[i][j] = "L"
                        found = True
                    if (
                        top in connectTop and
                        bottom in connectBottom or
                        left in blockLeft and
                        right in blockRight and
                        top not in blockTop and
                        bottom not in blockBottom
                    ):
                        pcb[i][j] = "|"
                        found = True
                    if (
                        left in connectLeft and
                        right in connectRight or
                        top in blockTop and
                        bottom in blockBottom and
                        left not in blockLeft and
                        right not in blockRight
                    ):
                        pcb[i][j] = "-"
                        found = True

    return pcb


def calcTime(pcb: list) -> int:
    costs = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }
    cost = 0
    for i in range(1, len(pcb) - 1):
        for j in range(1, len(pcb[i]) - 1):
            if pcb[i][j] in costs.keys():
                cost += costs[pcb[i][j]] * (i + (j - 1) * 1000)
                print(cost)

    return cost


def solveFirst(inputs: str) -> int:
    pcb = loadPCB(inputs)
    pcb = findComponents(pcb)
    return calcTime(pcb)


def solveSecond(inputs: str) -> int:
    return 0
