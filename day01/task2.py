with open("inputs.txt", "r") as f:
    data = f.read().split("\n")


hashTable = {"max": len(data)}
indexList = ["max"]



for element in data:
    if element in hashTable:
        hashTable[element] += 1
    else:
        indexList.append(element)
        hashTable[element] = 1

    start = False
    stop = False
    for i in range(len(indexList)-1, 0, -1):
        if indexList[i] == element:
            start = True
            if hashTable[indexList[i-1]] < hashTable[indexList[i]]:
                indexList[i] = indexList[i-1]
                indexList[i-1] = element
            else:
                break

        


print(indexList[-3:])
print(int(indexList[-1]) * int(indexList[-2])* int(indexList[-3]))
print(
    hashTable[indexList[-1]],
    hashTable[indexList[-2]],
    hashTable[indexList[-3]]
)