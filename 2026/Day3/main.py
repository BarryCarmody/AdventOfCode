from pathlib import Path

with open(Path(__file__).resolve().parent / "input.txt") as file:
    grid = [list(line.strip()) for line in file]

squares = 0
rows = len(grid)
cols = len(grid[0])

for r in range(rows): #Row of top left corner
    for c in range(cols): #Column of top left corner
        if grid[r][c] == ".":
            continue
        for l in range(1, min(cols - c, rows - r)): #Length of square sides
            if grid[r][c + l] == grid[r + l][c] == grid[r + l][c + l] == "#":
                squares += 1

print("Task 1: ", squares)

rotated = 0
ans = {}

for r in range(rows): #Row of top corner
    for c in range(cols): #Column of top corner
        if grid[r][c] == ".":
            continue

        for d1 in range(1, min(cols - c, rows - r)):
            for d2 in range(1, min(c + 1, rows - r - d1)):
                if grid[r + d2][c + d1] == grid[r + d1][c - d2] == grid[r + d2 + d1][c + d1 - d2] == "#":
                    rotated += 1

print("Task 2: ", int(rotated + squares))