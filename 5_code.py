import re
from collections import deque

buttons = []
with open("5_input.txt") as file:
    buttons = file.read().strip().split(" ")


def solve(curr, button):
    next = ""

    mult = re.search(r"\[\*(\d+)\]", button)
    if mult:
        next = str(int(curr) * int(mult[1]))

    div = re.search(r"\[\/(\d+)\]", button)
    if div:
        next = str(int(curr) // int(div[1]))

    rep = re.search(r"\[(\d+)->(\d+)\]", button)
    if rep:
        next = curr.replace(rep[1], rep[2])

    append = re.search(r"\[(\d+)\]", button)
    if append:
        next = curr + append[1] if curr != "0" else append[1]

    if "[oct]" == button:
        next = format(int(curr), "o")

    if "[bksp]" == button:
        next = curr[:-1] or "0"

    return next


combos = []
visited = set()
q = deque([([], "0")])
while q:
    path, str_val = q.popleft()
    combos.append((path, str_val))

    for button in buttons:
        next = solve(str_val, button)
        if len(next) <= 4 and next not in visited:
            visited.add(next)
            q.append((path + [button], next))


print("Part 1:", sum({int(combo[1]) for combo in combos if len(combo[0]) <= 3}))
print("Part 2:", sum({int(combo[1]) for combo in combos}))
