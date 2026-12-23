from collections import defaultdict
from pathlib import Path

nodes = []

with open(Path(__file__).resolve().parent / "input.txt") as file:
    for line in file:
        node = []
        for point in line.strip().split(','):
            node.append(int(point))
        nodes.append(node.copy())

#Union Find
parents = [i for i in range(len(nodes))]

def findParent(x):
    if parents[x] != x:
        return findParent(parents[x])

    return x

possibleConnections = []
for i, n in enumerate(nodes):
    for j, m in enumerate(nodes[:i]):
        dist = abs(n[0] - m[0])**2 + abs(n[1] - m[1])**2 + abs(n[2] - m[2])**2
        possibleConnections.append((dist, j, i))

possibleConnections.sort()

i = 0
connections = 0

while i < len(possibleConnections) and connections < 1000:
    _,a,b = possibleConnections[i]
    parentA = findParent(a)
    parentB = findParent(b)
    

    parents[a] = parentB
    parents[b] = parentB
    parents[parentA] = parentB

    i += 1
    connections += 1

counts = defaultdict(int) 

for i in range(len(parents)):
    v = findParent(i)
    counts[v] += 1

c = list(counts.values())
c.sort(reverse=True)

print("Task 1: ", c[0] * c[1]* c[2])

parents = [i for i in range(len(nodes))]
i = -1
connections = 1

while connections < len(nodes):
    i += 1
    _,a,b = possibleConnections[i]
    parentA = findParent(a)
    parentB = findParent(b)

    if parentA != parentB:
        connections += 1
    
    parents[a] = parentB
    parents[b] = parentB
    parents[parentA] = parentB

print("Task 2: ", nodes[possibleConnections[i][1]][0] * nodes[possibleConnections[i][2]][0])