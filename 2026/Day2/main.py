from pathlib import Path

with open(Path(__file__).resolve().parent / "input.txt") as file:
    for line in file:
        instructions = line.strip()

order = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

current = 'r'
travelled = 0

for step in instructions:
    travelled += order[step] - order[current]
    
    if order[step] <= order[current]:
        travelled += 6

    current = step

print("Task 1: ", travelled)

counts = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}

for step in instructions:
    counts[step] += 1

furthest = 0
current = 'r'

optimal = "rvbgyo" #Optimal traversal order

for char in optimal:
    if counts[char] > 0:
        if current == 'r' and char != 'r':
            furthest += order[char]
        else:    
            furthest += 6 + order[char] - order[current]
        counts[char] -= 1
        current = char

    furthest += counts[char] * 6

print("Task 2: ", furthest)
