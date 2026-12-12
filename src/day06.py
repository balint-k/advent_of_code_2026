from sqlite3 import connect

def manualToConnections(inputs: str) -> list:
    connections = []
    for line in inputs.splitlines():
        source = line.split("-")[0]
        targets = line.split("-")[1]
        for target in targets.split(","):
            connections.append([
                source, target
            ])
    return connections


def connectionToGrid(connections: list) -> dict:
    lights = {}

    for connection in connections:
        source = connection[0]
        target = connection[1]

        if source not in lights:
            lights[source] = [target]
        else:
            lights[source].append(target)

        if target not in lights:
            lights[target] = [source]
        else:
            lights[target].append(source)

    return lights


def getCorners(lights: dict) -> list:
    corners = []

    for light in lights:
        if len(lights[light]) == 2:
            corners.append(light)

    return corners


def calcDistance(node: str, distances: dict, lights: dict, distance: int = 0):
    if node not in distances or distances[node] > distance:
        distances[node] = distance
        for otherNode in lights[node]:
            calcDistance(otherNode, distances, lights, distance + 1)


def solveFirst(inputs: str) -> int:
    connections = manualToConnections(inputs)
    lights = connectionToGrid(connections)

    corners = getCorners(lights)

    distances = {}

    for corner in corners[:-1]:
        distances[corner] = {}
        calcDistance(corner, distances[corner], lights)

    for light in lights:
        middle = True
        first = distances[corners[0]][light]
        for corner in corners[:-1]:
            if distances[corner][light] != first:
                middle = False
                break
        if middle:
            break
    return light


def solveSecond(inputs: str) -> list:
    connections = manualToConnections(inputs)
    lights = connectionToGrid(connections)

    corners = getCorners(lights)
    distances = {}
    calcDistance(corners[0], distances, lights)

    sides = []
    for corner in corners:
        sides.append(distances[corner])

    size = max(sides) // 2

    map = []
    for row in range(size + 1):
        map.append(
            [None for x in range(size + 1)]
        )

    map[0][0] = corners[0]
    map[0][1] = lights[corners[0]][0]

    placed = [corners[0], lights[corners[0]][0]]
    for i in range(2, size + 1):
        for connection in lights[map[0][i-1]]:
            if len(lights[connection]) < 4 and connection not in placed:
                placed.append(connection)
                map[0][i] = connection

    for row in range(1, size + 1):
        for column in range(size + 1):
            for connection in lights[map[row-1][column]]:
                if connection not in placed:
                    placed.append(connection)
                    map[row][column] = connection

    coordinates = {}
    for i in range(size + 1):
        for j in range(size + 1):
            coordinates[map[i][j]] = [j, -i]

    print(coordinates['1'], coordinates['2'], coordinates['3'])

    expected1 = [47, 30]
    expected2= [29, 59]
    expected3 = [56, 35]

    def getDiff(A, B):
        return [A[0] - B[0], A[1] - B[1]]

    def add(A, B):
        return [A[0] + B[0], A[1] + B[1]]

    def rotate(A):
        return [A[1], - A[0]]

    for i in range(2):
        for i in range(4):
            diff = getDiff(expected1, coordinates['1'])
            for coordinate in coordinates:
                coordinates[coordinate] = add(coordinates[coordinate], diff)
            
            print(
                coordinates['1'], expected1, "|", 
                coordinates['2'], expected2, "|", 
                coordinates['3'], expected3
            )
            if (
                coordinates['1'] == expected1 and
                coordinates['2'] == expected2 and
                coordinates['3'] == expected3
            ):
                return coordinates["2026"]
            for coordinate in coordinates:
                coordinates[coordinate] = rotate(coordinates[coordinate])



        for coordinate in coordinates:
            coordinates[coordinate][1] = -coordinates[coordinate][-1]



    with open("out.txt", "w") as f:
        for row in map:
            for bulb in row:
                id = str(bulb).zfill(5)
                f.write(f" {id},")
            f.write("\n")

