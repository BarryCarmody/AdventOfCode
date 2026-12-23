from pathlib import Path

with open(Path(__file__).resolve().parent / "input.txt") as file:
    rotations = [line.strip() for line in file]

location = 50
zeros = 0

for rot in rotations:
    if rot[0] == "R":
        location += int(rot[1:])
    else:
        location -= int(rot[1:])
    
    
    location %= 100
    if location == 0:
        zeros += 1

print("Task 1: ", zeros)

zerosPassed = 0
location = 50

for rot in rotations:
    movement = int(rot[1:])
    zerosPassed += movement // 100
    movement %= 100

    if rot[0] == "R":
        location += movement
    else:
        location -= movement

    if location >= 100:
        zerosPassed += 1

    elif location <= 0 and location != -movement:
        zerosPassed += 1

    location %= 100


print("Task 2: ", zerosPassed)
