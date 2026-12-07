
with open("grid.txt", "r") as f:
    data = f.read().splitlines()


def convertInstruction(instruction: str):
    """
    XYZ-A,BF,CSD
    converted to
    [XYZ, A], [XYZ, BF], [XYZ, CSD]
    """
    start = int(instruction.split("-")[0])
    for finish in instruction.split("-")[1].split(","):
        yield [start, int(finish)]


lights = {}

for instruction in data:
    for lightA, lightB in (convertInstruction(instruction)):
        if lightA not in lights:
            lights[lightA] = [lightB]
        if lightB not in lights:
            lights[lightB] = [lightA]

        if lightB not in lights[lightA]:
            lights[lightA].append(lightB)
        if lightA not in lights[lightB]:
            lights[lightB].append(lightA)


corners = []
for i in lights:
    if len(lights[i]) == 2:
        corners.append(i)


def calcDistance(point, distances: dict, distance: int = 0):
    if point not in distances or distances[point] > distance + 1:
        distances[point] = distance
        for connection in lights[point]:
            calcDistance(connection, distances, distance + 1)


distances = {}


for corner in corners:
    distances[corner] = {}
    calcDistance(corner, distances[corner])

for element in lights:
    center = True
    first = distances[corners[0]][element]
    for corner in corners:
        if distances[corner][element] != first:
            center = False
            break

    if center:
        print(element)
        break
