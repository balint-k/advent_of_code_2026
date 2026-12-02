

with open("program.txt", "r") as f:
    data = list(f.read())

hashTable = {
    "r": 1,
    "o": 0,
    "y": 0,
    "g": 0,
    "b": 0,
    "v": 0,
}
for step in data:
    hashTable[step] += 1

data = []
for step in ["r", "v", "b", "g", "y", "o"]:
    data += [step for x in range(hashTable[step])]

# task 1 ujra

lookUpTable = {
    "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
    "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
    "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
    "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
    "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
    "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
}

steps = 0
print(data)
for i in range(len(data) - 1):
    steps += lookUpTable[data[i]][data[i + 1]]

print(steps)