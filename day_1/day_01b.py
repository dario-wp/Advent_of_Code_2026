with open("input.txt") as file:
    lines = file.readlines()

items = {}

for id in lines:
    id = id.strip()
    if id in items:
        items[id] += 1
    else:
        items[id] = 0

top_3_ids = sorted(items, key = items.get, reverse=False)[:3]

solution = int(top_3_ids[0]) * int(top_3_ids[1]) * int(top_3_ids[2])
print(solution)
