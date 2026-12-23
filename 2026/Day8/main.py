from pathlib import Path

with open(Path(__file__).resolve().parent / "input.txt") as file:
    for line in file:
        if "Seed:" in line:
            seed = line.strip().split()[-1]

        elif "Password start:" in line:
            passStart = int(line.strip().split()[-1])

        elif "Password length:" in line:
            passLength = int(line.strip().split()[-1])

seedLength = len(seed)      
requiredLength = passStart + passLength

step = 0

while len(seed) < requiredLength:
    seed += seed[step: 2*step + 1][::-1]
    step += 1

print("Task 1: ", seed[passStart - 1: passStart + passLength - 1])

# Requirements too high to simulate whole thing

def ceilSqrt(x):
    guess = 1
    while guess ** 2 < x:
        guess += 1

    return guess

def reverseTriangular(x):
    val = ceilSqrt(8 * x + 1)
    val -= 1
    val /= 2

    return val

def triangular(x):
    return (x*(x + 1)) // 2


passStart += 100000000000000
requiredLength += 100000000000000

# This step will be the step that adds the letters for the password
requiredSteps = int(round(reverseTriangular(requiredLength - seedLength) , 0))

#This will be the length of the string after all the steps are processed
finalStringLength = triangular(requiredSteps) + seedLength

#Only need seed up to requiredSteps * 2 because for every step you just add one the letters in range(requiredSteps to requiredSteps * 2) but reversed.
while len(seed) < requiredSteps*2:
    seed += seed[step: 2*step + 1][::-1]
    step += 1

# Segment added on in final step
tail = seed[requiredSteps: 2*requiredSteps + 1][::-1]

# Calculate needed section based on the distance from the end of the string
print("Task 2: ", tail[-(finalStringLength - passStart):-(finalStringLength - passStart) + passLength])