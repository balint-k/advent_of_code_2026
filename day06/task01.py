

with open("grid.txt", "r") as f:
    data = f.read().splitlines()


def convertInstruction(instruction: str):
    start = int(instruction.split("-")[0])
    for finish in instruction.split("-")[1].split(","):
        yield [start, int(finish)]


connections = []
for instruction in data:
    for connection in (convertInstruction(instruction)):
        connections.append(connection)


print(connections)