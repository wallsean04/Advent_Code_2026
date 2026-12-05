with open("Day_Three_input.txt", "r") as file:
    input_data = [line.strip() for line in file]

trees = set()

for y,row in enumerate(input_data):
    for x,symbol in enumerate(row):
        if symbol == "#":
            trees.add((x,y))

