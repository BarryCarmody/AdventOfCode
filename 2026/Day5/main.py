from pathlib import Path

#Microwave operations
def append(input: int, toAppend: int):
    return input*10 + toAppend

def multiply(input: int, value: int):
    return input * value

def divide(input: int, value: int):
    return input // value

def replace(input: int, toReplace: str, replacement: str):
    digits = list(str(input))

    for i in range(len(digits)):
        if digits[i] == toReplace:
            digits[i] = replacement

    return int("".join(digits))


def octal(input: int):
    oct = 0
    e = 0

    while input > 0:
        oct += (input % 8) * 10 ** e
        input //= 8
        e += 1

    return oct


def backspace(input: int):
    return input // 10

#Process Input

with open(Path(__file__).resolve().parent / "input.txt") as file:
    for line in file:
        buttons = line.strip().split(" ")


possibleOutputs = set()

def buttonPress(input:int, button:str):
    #Identify button and apply correct function
    if button == "[oct]":
        output = octal(input)

    elif button == "[bksp]":
        output = backspace(input)

    elif button[1] == '*':
        value = int(button[2:-1])
        output = multiply(input, value)

    elif button[1] == "/":
        value = int(button[2:-1])
        output = divide(input, value)

    elif button[2] == '-':
        v1, v2 = button[1], button[-2]
        output = replace(input, v1, v2)

    else:
        output = append(input, int(button[1:-1]))

    return output

for i in range(len(buttons)):
    after1 = buttonPress(0, buttons[i])
    for j in range(len(buttons)):
        after2 = buttonPress(after1, buttons[j])
        for k in range(len(buttons)):
            after3 = buttonPress(after2, buttons[k])
            possibleOutputs.add(after3)

print("Task 1: ", sum(possibleOutputs))

unlimitedOutputs = set([0])

startPoints = [0]

while startPoints:
    sp = startPoints.pop()

    for i in range(len(buttons)):
        screen = buttonPress(sp, buttons[i])

        if screen not in unlimitedOutputs and len(str(screen)) < 5:
            unlimitedOutputs.add(screen)
            startPoints.append(screen)

print("Task 2: ", sum(unlimitedOutputs))