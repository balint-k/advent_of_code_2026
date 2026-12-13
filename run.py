
import importlib


solved = [i for i in range(25)]

day = input("Which day's solution do you want to know?\n")

if int(day) in solved:
    with open(f"inputs/day{day.zfill(2)}.txt", "r") as f:
        data = f.read()

    module = importlib.import_module(f"src.day{day.zfill(2)}")
    solveFirst = getattr(module, "solveFirst")
    solveSecond = getattr(module, "solveSecond")

    print(f"First solution is: {solveFirst(data)}")
    print(f"Second solution is: {solveSecond(data)}")

else:
    print("This day is not solved yet")
