from collections import defaultdict
from itertools import product
from math import sqrt

graph = defaultdict(set)
with open("6_input.txt") as file:
    for line in file:
        src, dsts = line.strip().split("-")
        dsts = dsts.split(",")
        for dst in dsts:
            graph[src].add(dst)
            graph[dst].add(src)

num_lights = len(graph.keys())
square_side_len = int(sqrt(num_lights))

corner_lights = []
for src, dsts in graph.items():
    if len(dsts) == 2:
        corner_lights.append(src)


def find_light(top_left, symmetry, i, j):
    if i > 0 and j > 0:
        intersection = graph[grid[i - 1][j]].intersection(graph[grid[i][j - 1]])
        for light in intersection:
            if light not in visited:
                return light
    elif i > 0:
        for light in graph[grid[i - 1][j]]:
            if light not in visited and len(graph[light]) <= 3:
                return light
    elif j > 0:
        for k, light in enumerate(graph[grid[i][j - 1]]):
            if light not in visited and len(graph[light]) <= 3:
                if grid[i][j - 1] == top_left and k != symmetry:
                    continue
                return light

    return top_left


targets = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}

for top_left, symmetry in product(corner_lights, [0, 1]):
    grid = [[0] * square_side_len for _ in range(square_side_len)]
    visited = set()
    positions = {}

    for i in range(square_side_len):
        for j in range(square_side_len):
            grid[i][j] = find_light(top_left, symmetry, i, j)  # type: ignore
            visited.add(grid[i][j])
            if grid[i][j] in {"1", "2", "3"}:
                positions[grid[i][j]] = (i, j)

    if all(target in positions for target in targets):
        shifts = {
            (x - positions[target][0], y - positions[target][1])
            for target, (x, y) in targets.items()
        }
        if len(shifts) == 1:
            dx, dy = next(iter(shifts))
            for i in range(square_side_len):
                for j in range(square_side_len):
                    if grid[i][j] == "2026":
                        print(
                            f"Part 1: {grid[square_side_len // 2][square_side_len // 2]}"
                        )
                        print(f"Part 2: {i + dx},{j + dy}")
