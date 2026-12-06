
with open("barcodes.txt", "r") as f:
    data = f.read().splitlines()

step = 0

for barcode in data:
    for window in range(1, len(barcode) + 1):
        ok = True
        for start in range(window):

            char = ""
            for id in range(start, len(barcode), window):
                if barcode[id] == "?":
                    continue
                if char != "" and barcode[id] != char:
                    ok = False
                    break
                else:
                    char = barcode[id]

            if not ok:
                break

        if ok:
            step += window
            break

print(step)
