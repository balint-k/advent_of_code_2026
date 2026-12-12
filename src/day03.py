

def countSquares(inputs: str, rotate: bool = False) -> int:

    data = []
    for row in inputs.splitlines():
        data.append(list(row))

    #  data[sor][oszlop]
    #  negyzet

    count = 0
    rotations = [0]

    for meret in range(1, len(data) + 1):
        for sor in range(0, len(data) - meret):
            for oszlop in range(0, len(data) - meret):
                if rotate:
                    rotations = [x for x in range(meret)]

                for rotation in rotations:
                    if (
                        data[sor][oszlop + rotation] == "#" and
                        data[sor + rotation][oszlop + meret] == "#" and
                        data[sor + meret - rotation][oszlop] == "#" and
                        data[sor + meret][oszlop + meret - rotation] == "#"
                    ):
                        count += 1

    return count


def solveFirst(inputs: str) -> int:
    return countSquares(inputs)


def solveSecond(inputs: str) -> int:
    return countSquares(inputs, rotate = True)
