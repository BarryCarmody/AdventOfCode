from pathlib import Path

with open(Path(__file__).resolve().parent / "input.txt") as file:
    mainboard = [list(line.strip()) for line in file]
