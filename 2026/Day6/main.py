from pathlib import Path

adjacent = {}

def addConnection(l1:str, l2:str):
    if l1 not in adjacent:
        adjacent[l1] = []

    if l2 not in adjacent:
        adjacent[l2] = []

    adjacent[l1].append(l2)
    adjacent[l2].append(l1)


with open(Path(__file__).resolve().parent / "input.txt") as file:
    for line in file:
        line = line.strip()
        line = line.split('-')

        for connected in line[1].split(','):
            addConnection(line[0], connected)

#Locate corners
corners = []

for light in adjacent:
    if len(adjacent[light]) == 2:
        corners.append(light)

#Construct row 1

grid = []
startingCorner = 2
inserted = set([corners[startingCorner]])
row0 = [corners[startingCorner]]

row0.append(adjacent[row0[0]][0])
inserted.add(row0[-1])

while len(adjacent[row0[-1]]) > 2:
    for n in adjacent[row0[-1]]:
        if n not in row0 and len(adjacent[n]) < 4:
            row0.append(n)
            inserted.add(row0[-1])

grid.append(row0)

#Construct remaninder of grid

while len(inserted) < len(adjacent):
    row = []

    for i in range(len(grid[0])):
        for n in adjacent[grid[-1][i]]:
            if n not in inserted:
                row.append(n)
                inserted.add(n)
                break

    grid.append(row)

width = len(grid[0])

print("Task 1: ", grid[width // 2][width // 2])

# Target
# ID 1 location (47, 30)
target1 = (47, 30)
# ID 2 location (29, 59)
target2 = (29, 59)
# ID 3 location (56, 35)
target3 = (56, 35)

for i in range(width):
    for j in range(width):
        if grid[i][j] == "1":
            curr1 = (i, j)
        if grid[i][j] == "2":
            curr2 = (i, j)
        if grid[i][j] == "3":
            curr3 = (i, j)

        if grid[i][j] == "2026":
            curr2026 = (i, j)

# Changed startingCorner in line 32 until orientation was correct
# May also need to change the first step taken when creating the start row in line 36. [Change it to this: (row0.append(adjacent[row0[0]][1]))] 

if curr1[0] - curr2[0] == target1[0] - target2[0] and curr1[1] - curr2[1] == target1[1] - target2[1] and curr1[0] - curr3[0] == target1[0] - target3[0] and curr1[1] - curr3[1] == target1[1] - target3[1]:
    print("Orientation Correct")

else:
    print("Orientation Incorrect")

offset = (target1[0] - curr1[0], target1[1] - curr1[1])

print("Task 2: ", (curr2026[0] + offset[0], curr2026[1] + offset[1]))