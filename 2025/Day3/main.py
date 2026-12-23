from pathlib import Path

with open(Path(__file__).resolve().parent / "input.txt") as file:
    banks = []
    for line in file:
        banks.append(line.strip())

voltage = 0
for b in banks:
    highest = int(b[0])
    combo = int(b[0:2])
    for c in b[1:]:
        combo = max(highest * 10 + int(c), combo)
        highest = max(highest, int(c))
    voltage += int(combo)

print("Task 1: ", voltage)

voltage = 0

for b in banks:
    d12 = [int(b[0:i]) for i in range(1, 13)]
    d12.insert(0, 0)

    for i in range(len(b)):
        for j in range(min(12, i), 0, -1):
            d12[j] = max(d12[j - 1] * 10 + int(b[i]), d12[j])

    voltage += d12[-1]

print("Task 2: ", voltage)
