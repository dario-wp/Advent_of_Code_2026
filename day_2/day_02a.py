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
current_position = 0
distance = 0
for line in lines:
    for c in line:
        if current_position == colours.get(c):
            distance += 6
        elif current_position < colours.get(c):
            distance += colours.get(c)-current_position
            current_position = colours.get(c)
        else:
            distance += (5 - (current_position - colours.get(c) - 1))
            current_position = colours.get(c)
print(distance)