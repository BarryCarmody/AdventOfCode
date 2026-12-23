from pathlib import Path

worksheet = []

with open(Path(__file__).resolve().parent / "input.txt") as file:
    for line in file:
        worksheet.append(line.strip().split())

total = 0

for i in range(len(worksheet[0])):
    if worksheet[-1][i] == "+":
        sub = 0
        for j in range(len(worksheet) - 1):
            sub += int(worksheet[j][i])

    else:
        sub = 1
        for j in range(len(worksheet) - 1):
            sub *= int(worksheet[j][i])

    total += sub

print("Task 1: ", total)

total = 0

lines = []

with open("Day6/input.txt") as file:
    for line in file:
        lines.append(line)

curr = []
s = 0

for i in range(len(lines[0])):
    curr.append("")
    for j in range(len(lines) - 1):
        if lines[j][i] != " ":
            curr[-1] += lines[j][i]

    if curr[-1] == "":
        curr.pop()

        if worksheet[-1][s] == "+":
            sub = 0
            while curr:
                sub += int(curr.pop())

        else:
            sub = 1
            while curr:
                sub *= int(curr.pop())

        s += 1
        total += sub

if curr:
    curr.pop()

    if worksheet[-1][s] == "+":
        sub = 0
        while curr:
            sub += int(curr.pop())

    else:
        sub = 1
        while curr:
            sub *= int(curr.pop())

    s += 1
    total += sub

print("Task 2: ", total)