


"""
Holnapra:
barcode egy szalag
ablakokat növelve
megnézni hogy az ablak ismétlődik-e tőle jobbra (offsetelés)
"""


with open("barcodes.txt", "r") as f:
    data = f.read().splitlines()

step = 0



for barcode in data:
    if "?" in barcode:
        pass



barcode = "o??v???y"



hossz = len(barcode)
barcode = barcode + barcode
for ablakSzelesseg in [5]: #range(1, hossz +1):
    for offset in range(ablakSzelesseg):

        match = []
        for char in ablakSzelesseg:
            
