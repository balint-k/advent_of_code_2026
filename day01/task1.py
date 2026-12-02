

with open("inputs.txt", "r") as f:
    data = f.read().split("\n")

hashTable = {
    "first": 0,
    "second": 0,
    "third": 0
}

first = "first"
second = "second"
third = "third"


for element in data:
    if element in hashTable:
        hashTable[element] += 1
    else:
        hashTable[element] = 1

    if element not in [first, second, third] and hashTable[element] > hashTable[third]:
        if hashTable[element] > hashTable[first]:
            third = second
            second = first
            first = element
        elif hashTable[element] > hashTable[second]:
            third = second
            second = element
        else:
            third = element
    elif element in [first, second, third]:
        if hashTable[second] > hashTable[first]:
            second = first
            first = element
        elif hashTable[third] > hashTable[second]:
            third = second
            second = element

    
print(first, second, third)
print(int(first) * int(second) * int(third))