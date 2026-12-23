from pathlib import Path

grid = []
with open(Path(__file__).resolve().parent / "input.txt") as file:
    for line in file:
        grid.append(line.strip())

splits = 0
curr = [c == "S" for c in grid[0]]
curr.insert(0, False)
curr.append(False)

for line in grid[1:]:
    prev = curr
    curr = [False] * len(prev)

    for i in range(len(prev) - 2):
        if line[i - 1] == "^" and prev[i]:
            splits += 1
            curr[i - 1] = True
            curr[i + 1] = True

        elif prev[i]:
            curr[i] = True

print("Task 1: ", splits)

curr = [1 if c == "S" else 0 for c in grid[0]]
curr.insert(0, 0)
curr.append(0)

for line in grid[1:]:
    prev = curr
    curr = [0] * len(prev)

    for i in range(len(prev)):
        if i < len(line) and line[i - 1] == "^":
            curr[i - 1] += prev[i]
            curr[i + 1] += prev[i]

        else:
            curr[i] += prev[i]

print("Task 2: ", sum(curr))