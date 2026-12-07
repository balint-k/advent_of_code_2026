
import matplotlib.pyplot as plt

with open("example.txt", "r") as f:
    data = f.read().splitlines()

points = {}


def evaluate(instruction: str) -> bool:
    point = instruction.split(" ")[0]

    if "at" in instruction:
        coordinates = instruction.split(" ")[-1].split(",")
        x = int(coordinates[0])
        y = int(coordinates[1])
        points[point] = [x, y]
        return True
    if "from" in instruction:
        otherPoint = instruction.split(" ")[-1]
        if otherPoint in points:
            differences = instruction.split(" ")[2].split(",")
            x = int(differences[0]) + points[otherPoint][0]
            y = int(differences[1]) + points[otherPoint][1]
            points[point] = [x, y]
            return True
        if point in points:
            differences = instruction.split(" ")[2].split(",")
            x = points[point][0] - int(differences[0])
            y = points[point][1] - int(differences[1])
            points[otherPoint] = [x, y]
            return True

    if "between" in instruction:
        otherPoint1 = instruction.split(" ")[-1]
        otherPoint2 = instruction.split(" ")[-3]
        if otherPoint1 in points and otherPoint2 in points:
            x = int((points[otherPoint1][0] + points[otherPoint2][0]) / 2)
            y = int((points[otherPoint1][1] + points[otherPoint2][1]) / 2)
            points[point] = [x, y]
            return True
        if point in points and otherPoint1 in points:
            x = int((2 * points[point][0] - points[otherPoint1][0]))
            y = int((2 * points[point][1] - points[otherPoint1][1]))
            points[otherPoint2] = [x, y]
            return True
        if point in points and otherPoint2 in points:
            x = int((2 * points[point][0] - points[otherPoint2][0]))
            y = int((2 * points[point][1] - points[otherPoint2][1]))
            points[otherPoint1] = [x, y]
            return True
    return False


index = 0

while data:
    if evaluate(data[index]):
        print(data[index])
        data.pop(index)
    else:
        index += 1
    if index == len(data):
        index = 0
    if "SHOVEL" in points:
        data = []


print(points["SHOVEL"])

