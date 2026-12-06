steps = ""
with open("2_input.txt") as file:
    steps = file.read().strip()

key = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def calc_distance(a, b):
    if key[b] < key[a]:
        return (len(key) - 1 - key[a]) + (key[b] + 1)
    elif key[b] > key[a]:
        return key[b] - key[a]
    else:
        return len(key)


distance = 0
curr = "r"
for step in steps:
    distance += calc_distance(curr, step)
    curr = step
print("Part 1:", distance)

sort_order = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}
sorted_steps = sorted(steps, key=lambda step: sort_order[step])
distance = 0
curr = "r"
for step in sorted_steps:
    distance += calc_distance(curr, step)
    curr = step
print("Part 2:", distance)
