

def loadParameters(inputs: str) -> dict:
    parameters = {}
    for line in inputs.splitlines():
        if "Seed" in line:
            parameters["Seed"] = line.split(" ")[1]
        if "Password start" in line:
            parameters["Start"] = int(line.split(" ")[2])
        if "Password length" in line:
            parameters["Lenght"] = int(line.split(" ")[2])
    return parameters


def generatePassword(parameters: dict) -> str:
    #  TODO
    index = 1
    password = parameters["Seed"] + parameters["Seed"][0]

    while len(password) < parameters["Start"] + parameters["Lenght"]:
        password = password + password[2 * index:index - 1:-1]
        index += 1
    start = parameters["Start"] - 1
    stop = parameters["Start"] - 1 + parameters["Lenght"]
    with open("out.txt", "w") as f:
        f.write(password)

    return password[start:stop]


def solveFirst(inputs: str) -> str:
    parameters = loadParameters(inputs)
    return generatePassword(parameters)


def solveSecond(inputs: str) -> str:
    parameters = loadParameters(inputs)
    #  parameters["Start"] += 100000000000000
    return generatePassword(parameters)
