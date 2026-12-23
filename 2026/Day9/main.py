from pathlib import Path

with open(Path(__file__).resolve().parent / "input.txt") as file:
    mainboard = [list(line.strip()) for line in file]


directions = [(-1, 0), (0, -1), (1, 0), (0, 1)]
rows = len(mainboard)
cols = len(mainboard[0])
incoming = [[-1 for _ in range(cols)] for _ in range(rows)]
possible = [[-1 for _ in range(cols)] for _ in range(rows)]

def checkKnowable(row, col):
    incMap = {12: "J", 10: "|", 9: "L", 6: "7", 5: "-", 3: "F"}
    points = 0 #Top, Left, Bottom, Right Binary

    if incoming[row][col] == 2:
        if row > 0 and mainboard[row - 1][col] in "7|F":
            points += 8

        if col > 0 and mainboard[row][col - 1] in "-LF":
            points += 4

        if row + 1 < rows and mainboard[row + 1][col] in "J|L":
            points += 2

        if col + 1 < cols and mainboard[row][col + 1] in "-7J":
            points += 1
        
    elif possible[row][col] == 2:         
        if row > 0 and mainboard[row - 1][col] in ".F|7":
            points += 8

        if col > 0 and mainboard[row][col - 1] in ".-LF":
            points += 4

        if row + 1 < rows and mainboard[row + 1][col] in ".|JL":
            points += 2

        if col + 1 < cols and mainboard[row][col + 1] in ".-J7":
            points += 1

    
    if points != 0:
        mainboard[row][col] = incMap[points]
        if row > 0 and mainboard[row - 1][col] == ".":
            checkAdjacent(row - 1, col)
            checkKnowable(row - 1, col)

        if col > 0 and mainboard[row][col - 1] == ".":
            checkAdjacent(row, col - 1)
            checkKnowable(row, col - 1)

        if row + 1 < rows and mainboard[row + 1][col] == ".":
            checkAdjacent(row + 1, col)
            checkKnowable(row + 1, col)

        if col + 1 < cols and mainboard[row][col + 1] == ".":
            checkAdjacent(row, col + 1)
            checkKnowable(row, col + 1)
        return True

    return False

def checkAdjacent(r, c):
    if mainboard[r][c] != ".":
        return

    possible[r][c] = 0
    incoming[r][c] = 0
    for dr, dc in directions:
        tempr = dr + r
        tempc = dc + c

        if 0 <= tempr < rows and 0 <= tempc < cols:
            if mainboard[tempr][tempc] == ".":
                possible[r][c] += 1

            elif mainboard[tempr][tempc] == "F":
                if dr == -1 or dc == -1:
                    possible[r][c] += 1
                    incoming[r][c] += 1

            elif mainboard[tempr][tempc] == "|":
                if dr == -1 or dr == 1:
                    possible[r][c] += 1
                    incoming[r][c] += 1

            elif mainboard[tempr][tempc] == "L":
                if dc == -1 or dr == 1:
                    possible[r][c] += 1
                    incoming[r][c] += 1

            elif mainboard[tempr][tempc] == "-":
                if dc == -1 or dc == 1:
                    possible[r][c] += 1
                    incoming[r][c] += 1

            elif mainboard[tempr][tempc] == "J":
                if dr == 1 or dc == 1:
                    possible[r][c] += 1
                    incoming[r][c] += 1

            elif mainboard[tempr][tempc] == "7":
                if dr == -1 or dc == 1:
                    possible[r][c] += 1
                    incoming[r][c] += 1


for r in range(rows):
    for c in range(cols):
        checkAdjacent(r, c)
        checkKnowable(r, c)


def checkTime():
    time = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, ".": 0, "#": 0}
    totalTime = 0

    for r in range(rows):
        for c in range(cols):
            totalTime += (r + c * 1000 + 1) * time[mainboard[r][c]]

    return totalTime

print("Task 1: ", checkTime())

hashCount = 0
for r in range(rows):
    for c in range(cols):
        if mainboard[r][c] == '#':
            hashCount += 1

#Top, Left, Bottom, Right 
connections = {"F": [False, False, True, True],
               "J": [True, True, False, False],
               "|": [True, False, True, False],
               "-": [False, True, False, True],
               "7": [False, True, True, False],
               "L": [True, False, False, True],
               "#": [False, False, False, False]}

def validPiece(r, c, piece):
    if (r == 0 and connections[piece][0]) or (r > 0 and connections[piece][0] != connections[mainboard[r - 1][c]][2]):
        return False

    if (c == 0 and connections[piece][1]) or (c > 0 and connections[piece][1] != connections[mainboard[r][c - 1]][3]):
        return False

    if (r + 1 == rows and connections[piece][2]) or (r + 1 < rows and mainboard[r + 1][c] != '.' and connections[piece][2] != connections[mainboard[r + 1][c]][0]):
        return False

    if (c + 1 == cols and connections[piece][3]) or (c + 1 < cols and mainboard[r][c + 1] != '.' and connections[piece][3] != connections[mainboard[r][c + 1]][1]):
        return False

    return True

pieces = ["F", "L", "7", "-", "|", "J"]

visited = set()

def step(r, c):
    for i, con in enumerate(connections[mainboard[r][c]]):
        if con:
            tr, tc = r + directions[i][0], c + directions[i][1]
            if (tr, tc) not in visited:
                visited.add((tr, tc))
                step(tr, tc, (i + 2) % 4)

def checkLoop():
    global visited
    visited.add((0,0))
    for i, con in enumerate(connections[mainboard[0][0]]):
        if con:
            step(0, 0, i)
            break

    return (len(visited) == (rows * cols) - hashCount)


def backtrack(r, c):
    global visited
    if r == rows:
        visited = set()
        if checkLoop():
            print("Task 2: ", checkTime())
        return True 

    found = False
    
    if mainboard[r][c] != '.':
        # move to next step
        if c + 1 == cols:
            found = backtrack(r + 1, 0)
        else:
            found = backtrack(r, c + 1)

        return found

    
    for p in pieces:
        if validPiece(r, c, p):
            mainboard[r][c] = p
            if c + 1 == cols:
                found = backtrack(r + 1, 0)

            else:
                found = backtrack(r, c + 1)

            mainboard[r][c] = '.'

            if found:
                mainboard[r][c] = p
                break

    
    mainboard[r][c] = '.'
    return False

backtrack(0, 0)
