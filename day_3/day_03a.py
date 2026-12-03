from pprint import pprint, pp

file_path = "input.txt"

with open(file_path) as file:
    lines = file.readlines()

grid = []

for line in lines:
    grid.append(list(line.strip()))

rows = len(grid)
cols = len(grid[0])
count = 0

for r in range(len(grid)):
    for c in range(len(grid[r])):
        if grid[r][c] == "#":
            k = 1
            while r + k < rows and c + k < cols:
                if grid[r][c+k] == "#" and grid[r+k][c] == "#" and grid[r+k][c+k] == "#":
                    count += 1
                k += 1

print(count)