from pathlib import Path
from collections import deque

with open(Path(__file__).resolve().parent / "input.txt") as file:
    instructions = [line.strip() for line in file]

presses = 0

for inst in instructions:
    indicator, *wiring, joltage = inst.split()

    target = 0
    for i, s in enumerate(indicator[1:-1]):
        if s == "#":
            target += 2**i

    steps = []
    for s in wiring:
        steps.append(sum(2**int(n) for n in s[1:-1].split(',')))

    reached = [-1] * (2 ** (len(indicator) - 2))
    reached[0] = 0

    toExplore = deque([0])

    while toExplore:
        exp = toExplore.popleft()
        for s in steps:
            t = exp ^ s
            if t == target:
                presses += reached[exp] + 1
                break
                
            if reached[t] == -1:
                toExplore.append(t)
                reached[t] = reached[exp] + 1

        else:
            continue
        break

print("Task 1: ", presses)

for inst in instructions:
    indicator, *wiring, joltage = inst.split()