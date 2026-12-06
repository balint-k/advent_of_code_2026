

with open("barcodes.txt", "r") as f:
    data = f.read().splitlines()

step = 0

for barcode in data:
    hossz = len(barcode)
    for ablakSzelesseg in range(1, hossz + 1):
        passCheck = True
        for start in range(ablakSzelesseg):
            id = start
            stop = False
            char = ""

            while not stop:
                if barcode[id] != "?":
                    if char != "" and barcode[id] != char:
                        stop = True
                        passCheck = False
                    else:
                        char = barcode[id]
                id += ablakSzelesseg

                if id >= hossz:
                    stop = True

        if passCheck:
            step += ablakSzelesseg
            break

print(step)