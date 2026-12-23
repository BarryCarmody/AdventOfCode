from pathlib import Path

instructions = {}

with open(Path(__file__).resolve().parent / "input.txt") as file:
    for line in file:
        line = line.split()
        instructions[line[0]] = line[1:]

# A lot of unrelated instructions included, so isolate required instructions
preReqs = {} # Count
postReqs = {} # List of locations

identifyPreReqs = ['SHOVEL']
postReqs['SHOVEL'] = set()

def getPreReqs(location: str):
    instruct = instructions[location]

    # Given Location
    if instruct[1] == 'at':
        preReqs[location] = 0
        return

    # Relative to point
    if instruct[1][0] == "+" or instruct[1][0] == "-":
        preReqs[location] = 1
        if instruct[-1] not in postReqs:
            postReqs[instruct[-1]] = set()
            identifyPreReqs.append(instruct[-1])
        postReqs[instruct[-1]].add(location)
        return

    # Between points
    if instruct[1] == "between":
        if instruct[2] not in postReqs:
            postReqs[instruct[2]] = set()
            identifyPreReqs.append(instruct[2])
        
        if instruct[4] not in postReqs:
            postReqs[instruct[4]] = set()
            identifyPreReqs.append(instruct[4])

        preReqs[location] = 2
        postReqs[instruct[2]].add(location)
        postReqs[instruct[4]].add(location)
        return

# Identify all required Locations
while identifyPreReqs:
    location = identifyPreReqs.pop() 
    getPreReqs(location)

locatable = []
known = {}

for l in preReqs:
    if preReqs[l] == 0:
        locatable.append(l)

def locate(location):
    instruct = instructions[location]
    # Given Location
    if instruct[1] == 'at':
        known[location] = (int(instruct[-1].split(',')[0]), int(instruct[-1].split(',')[1]))
    
    elif instruct[1][0] == "+" or instruct[1][0] == "-":
        known[location] = (known[instruct[-1]][0] + int(instruct[1].split(',')[0]), known[instruct[-1]][1] + int(instruct[1].split(',')[1]))

    elif instruct[1] == "between":
        l1, l2 = instruct[2], instruct[4]
        known[location] = ((known[l1][0] + known[l2][0]) // 2, (known[l1][1] + known[l2][1]) // 2)

    
    for step in postReqs[location]:
        preReqs[step] -= 1
        if preReqs[step] == 0:
            locatable.append(step)
    

while locatable:
    locating = locatable.pop()
    locate(locating)


print("Task 1: ", known["SHOVEL"])

modInstructions = {}
modPostReqs = {}
modLocatable = []
modLocation = {}
seen = set()


def extractInstructions(line):
    line = line.strip()
    line = line.split()

    focus = line[0]

    if focus not in modInstructions:
        modInstructions[focus] = []
        modPostReqs[focus] = {}

    if len(line) == 4:
        modInstructions[focus].append([0, (int(line[-1].split(',')[0]), int(line[-1].split(',')[1]))])
        modLocatable.append(focus)
        seen.add(focus)

    elif len(line) == 5:
        end = line[-1]

        if end not in modInstructions:
            modInstructions[end] = []
            modPostReqs[end] = {}

        modPostReqs[end][focus] = len(modInstructions[focus])
        modInstructions[focus].append([1, end, (int(line[2].split(',')[0]), int(line[2].split(',')[1]))])

        modPostReqs[focus][end] = len(modInstructions[end])
        modInstructions[end].append([1, focus, (-int(line[2].split(',')[0]), -int(line[2].split(',')[1]))])

    else:
        end1, end2 = line[-3], line[-1]

        if end1 not in modInstructions:
            modInstructions[end1] = []
            modPostReqs[end1] = {}

        if end2 not in modInstructions:
            modInstructions[end2] = []
            modPostReqs[end2] = {}

        modPostReqs[end1][focus] = len(modInstructions[focus])
        modPostReqs[end2][focus] = len(modInstructions[focus])
        modInstructions[focus].append([2, "mid", end1, end2])

        modPostReqs[focus][end1] = len(modInstructions[end1])
        modPostReqs[end2][end1] = len(modInstructions[end1])
        modInstructions[end1].append([2, "end", focus, end2])

        modPostReqs[focus][end2] = len(modInstructions[end2])
        modPostReqs[end1][end2] = len(modInstructions[end2])
        modInstructions[end2].append([2, "end", focus, end1])


with open(Path(__file__).resolve().parent / "input.txt") as file:
    for line in file:
        extractInstructions(line)


def newLocate(loc):
    # Calcuate location
    for method in modInstructions[loc]:
        if method[0] == 0:
            if len(method) == 2:
                modLocation[loc] = method[-1]

            elif len(method) == 3:
                modLocation[loc] = (modLocation[method[1]][0] + method[2][0], modLocation[method[1]][1] + method[2][1])

            else:
                if method[1] == "mid":
                    modLocation[loc] = ((modLocation[method[2]][0] + modLocation[method[3]][0]) // 2, (modLocation[method[2]][1] + modLocation[method[3]][1]) // 2)

                else:
                    modLocation[loc] = (2*modLocation[method[2]][0] - modLocation[method[3]][0], 2*modLocation[method[2]][1] - modLocation[method[3]][1])

            break

    # Deal with post requirements
    for pr in modPostReqs[loc]:
        if pr in seen:
            continue
        modInstructions[pr][modPostReqs[loc][pr]][0] -= 1

        if modInstructions[pr][modPostReqs[loc][pr]][0] == 0:
            modLocatable.append(pr)
            seen.add(pr)



while modLocatable:
    locating = modLocatable.pop()
    newLocate(locating)


print(modLocation['WNCK'])

#print("Task 2: ", modLocation["X"])