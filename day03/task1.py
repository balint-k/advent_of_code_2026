

with open("forest.txt", "r") as f:
    data = f.read().splitlines()

    for i in range(len(data)):
        data[i] = list(data[i])

#  data[sor][oszlop]
#  negyzet

count = 0

for meret in range(1, len(data) + 1):
    for sor in range(len(data) - meret):
        for oszlop in range(len(data) - meret):
            if (
                data[sor][oszlop] == "#" and 
                data[sor][oszlop + meret] == "#" and 
                data[sor + meret][oszlop] == "#" and 
                data[sor + meret][oszlop + meret] == "#"
            ):
                count += 1

print(count)
