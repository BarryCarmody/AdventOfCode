from pathlib import Path

with open(Path(__file__).resolve().parent / "input.txt") as file:
    barcodes = [line.strip() for line in file]


# barcodes = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]

requiredInstructions = 0

def validInstructionLength(barcode: str, length: int):
    instruction = list(barcode[:length])

    for i in range(length, len(barcode)):
        if instruction[i % length] == "?":
            instruction[i % length] = barcode[i]

        if instruction[i % length] != barcode[i] and barcode[i] != "?":
            return False

    return True


for code in barcodes:
    for l in range(1, len(code)):
        if validInstructionLength(code, l):
            requiredInstructions += l
            break

    else:
        requiredInstructions += len(code)

print("Task 1: ", requiredInstructions)

masterBarcode = ""

with open(Path(__file__).resolve().parent / "input.txt") as file:
    for line in file:
        masterBarcode += line.strip()

for l in range(1, len(masterBarcode)):
    if validInstructionLength(masterBarcode, l):
        print("Task 2: ", l)
        break

else:
    print("Task 2: ", len(masterBarcode))