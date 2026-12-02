with open("input.txt") as file:
    lines = file.readlines()

colours = {
    "r": 0, 
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

items = {    
    "r": 0, 
    "v": 0,
    "b": 0,
    "g": 0,
    "y": 0,
    "o": 0,
}

current_position = 0
distance = 0
new_programm = ""

for line in lines:
    for c in line:
        items[c] += 1
for c in items:
    for i in range(items[c]):
        new_programm += c

for c in new_programm:
    if current_position == colours.get(c):
        distance += 6
    elif current_position < colours.get(c):
        distance += colours.get(c)-current_position
        current_position = colours.get(c)
    else:
        distance += (5 - (current_position - colours.get(c) - 1))
        current_position = colours.get(c)
print(distance)