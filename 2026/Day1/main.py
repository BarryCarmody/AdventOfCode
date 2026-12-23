from pathlib import Path

occurences = {}

with open(Path(__file__).resolve().parent / "input.txt") as file:
    for numstring in file:
        n = int(numstring.strip())

        if n not in occurences:
            occurences[n] = 0

        occurences[n] += 1

keyVals = [(k, occurences[k]) for k in occurences]

keyVals.sort(key=lambda x: -x[-1])

task1 = keyVals[0][0] * keyVals[1][0] * keyVals[2][0]

print("Task 1: ", task1)

task2 = keyVals[-1][0] * keyVals[-2][0] * keyVals [-3][0]

print("Task 2: ", task2)