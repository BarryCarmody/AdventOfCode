from pathlib import Path

with open(Path(__file__).resolve().parent / "input.txt") as file:
    for line in file:
        idRanges = (line.strip().split(','))


total = 0
for r in idRanges:
    s, e = int(r.split('-')[0]), int( r.split('-')[1])
    for n in range(s, e + 1):
        n = str(n)
        if n[:len(n)//2] == n[len(n)//2:]:
            total += int(n)

print("Task 1: ", total)

def checkInvalid(x):
    for l in range(1, (len(x) // 2) + 1):
        for m in range(0, len(x), l):
            if x[0 : l] != x[m : m + l]:
                break

        else:
            return True

    return False

total = 0
for r in idRanges:
    s, e = int(r.split('-')[0]), int( r.split('-')[1])
    for n in range(s, e + 1):
        if checkInvalid(str(n)):
            total += n

print("Task 2: ", total)