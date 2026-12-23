from collections import defaultdict
from pathlib import Path

with open(Path(__file__).resolve().parent / "input.txt") as file:
    points = [(int(line.strip().split(',')[0]), int(line.strip().split(',')[1])) for line in file]

biggest = 0
for i, p in enumerate(points):
    for j, q in enumerate(points[:i]):
        area = (abs(p[0] - q[0]) + 1) * (abs(p[1] - q[1]) + 1)
        biggest = max(biggest, area)

print("Task 1: ", biggest)

def lineCrossesHorizontal(x1, y1, x2, y2):
    crosses = 0
    for i in range(len(points)):
        if points[i - 1][0] == points[i][0] or points[i][1] > y2 or points[i][1] < y1:
            continue

        if min(points[i][0], points[i - 1][0]) < x1 < max(points[i][0], points[i - 1][0]):
            crosses += 1

    return crosses

def lineCrossesVertical(x1, y1, x2, y2):
    crosses = 0
    for i in range(len(points)):
        if points[i - 1][1] == points[i][1] or points[i][0] > x2 or points[i][0] < x1:
            continue

        if min(points[i][1], points[i - 1][1]) < y1 < max(points[i][1], points[i - 1][1]):
            crosses += 1

    return crosses

best = 0

for i, p in enumerate(points):
    for q in points[:i]:
        if p[0] == q[0] or p[1] == q[1]:
            continue

        x1, x2 = min(p[0], q[0]) + 0.5, max(p[0], q[0]) - 0.5
        y1, y2 = min(p[1], q[1]) + 0.5, max(p[1], q[1]) - 0.5

        if lineCrossesHorizontal(x1, y1, x1, y2) == 0 and lineCrossesHorizontal(x2, y1, x2, y2) == 0 and lineCrossesVertical(x1, y1, x2, y1) == 0 and lineCrossesVertical(x1, y2, x2, y2) == 0 and lineCrossesHorizontal(x1, 0, x1, y1) % 2 == 1:
            best = max(best, (abs(p[0] - q[0]) + 1) * (abs(p[1] - q[1]) + 1))

print("Task 2: ", best)

