from pprint import pprint, pp

file_path = "input.txt"

with open(file_path) as file:
    lines = file.readlines()

grid = []
count = 0
trees = set()

for line in lines:
    grid.append(list(line.strip()))

for y in range(len(grid)):
    for x in range(len(grid[y])):
        if grid[y][x] == "#":
            trees.add((x,y))

for (x1,y1) in trees:
    for (x2,y2) in trees:
        if (x1,y1) != (x2,y2): # ignore case where the elements are the same
            dx = x2 - x1 # Diference in x
            dy= y2 - y1 # difference in y

            # Rotate (dx, dy) 90 degrees: (-dy,  dx)
            corner_1 = (x1 - dy, y1 + dx)
            corner_2 = (x2 - dy, y2 + dx)

            if corner_1 in trees and corner_2 in trees:
                count += 1

print(count // 4) # Jedes Quadrat wird viel mal gefunden.
        