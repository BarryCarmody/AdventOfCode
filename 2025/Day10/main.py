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

def valid(joltage, current):
    for j, c in zip(joltage, current):
        if c > j:
            return False

    return True

total = 0
forg = 0

for inst in instructions:
    forg += 1
    indicator, *wiring, joltage = inst.split()
    joltage = list(map(int, joltage[1:-1].split(',')))
    options = {tuple([0] * len(joltage)): 0}

    for s in wiring:
        s = [int(n) for n in s[1:-1].split(',')]
        new_options = options.copy()
        for o in options:
            m = 0
            while True:
                m += 1
                new_option = tuple(o[i] + m if i in s else o[i] for i in range(len(joltage)))
                if valid(joltage, new_option):
                    new_options[new_option] = min(new_options.get(new_option, float('inf')), options[o] + m)
                else:
                    break


        options = new_options.copy()

    if tuple(joltage) in new_options:
        total += new_options[tuple(joltage)]


print("Task 2: ", total)
