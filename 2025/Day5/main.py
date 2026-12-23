from pathlib import Path

freshRanges = []
availableIngredients = []
gap = False

with open(Path(__file__).resolve().parent / "input.txt") as file:
    for line in file:
        if line.strip() == "":
            gap = True

        elif gap:
            availableIngredients.append(int(line.strip()))

        else:
            freshRanges.append(line.strip())

freshRanges.sort(key=lambda x: int(x.split('-')[0]))

fRange = [[int(freshRanges[0].split('-')[0]), int(freshRanges[0].split('-')[1])]]

availableIngredients.sort()

for f in freshRanges[1:]:
    s, e = int(f.split('-')[0]), int(f.split('-')[1])

    if s <= fRange[-1][1]:
        fRange[-1][1] = max(fRange[-1][1], e)

    else:
        fRange.append([s, e])

fresh = 0
i = 0

for f in availableIngredients:
    if i == len(fRange):
        break

    else:
        while i < len(fRange) and fRange[i][1] < f:
            i += 1

        if i < len(fRange) and fRange[i][0] <= f:
            fresh += 1

print("Task 1: ", fresh)

freshIDs = 0

for s,e in fRange:
    freshIDs += e - s + 1

print("Task 2: ", freshIDs)