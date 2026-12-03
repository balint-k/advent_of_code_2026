


with open("forest.txt", "r") as f:
    data = f.read().splitlines()

    for i in range(len(data)):
        data[i] = list(data[i])

#  data[sor][oszlop]

step = 0
maxSize = min(len(data), len(data[0])) + 1

for meret in range(1, maxSize):
    for sor in range(0, len(data) - meret):
        for oszlop in range(0, len(data[sor]) - meret):
            for rotation in range(meret):
                if (
                    data[sor][oszlop + rotation] == "#" and 
                    data[sor + rotation][oszlop + meret] == "#" and 
                    data[sor + meret -rotation][oszlop] == "#" and 
                    data[sor + meret][oszlop + meret - rotation] == "#"
                ):
                    step += 1

print(step)
