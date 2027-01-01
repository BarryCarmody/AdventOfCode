from pathlib import Path

adjacent = {}
with open(Path(__file__).resolve().parent / "input.txt") as file:
    for line in file:
        point, *adj = line.strip().split()
        adjacent[point[:-1]] = adj

paths = 0

def dfs(node):
    global paths
    for adj in adjacent[node]:
        if adj == "out":
            paths += 1
            continue

        dfs(adj)

dfs('you')

print("Task 1: ", paths)