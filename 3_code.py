grid = []
with open("3_input.txt") as file:
    for line in file:
        grid.append(list(line.strip()))

m = len(grid)
n = len(grid[0])

grid_aligned_sqaures = 0
for i in range(m):
    for j in range(n):
        if grid[i][j] == "#":
            k = 1
            while i + k < m and j + k < n:
                if (
                    grid[i + k][j] == "#"
                    and grid[i][j + k] == "#"
                    and grid[i + k][j + k] == "#"
                ):
                    grid_aligned_sqaures += 1
                k += 1
print("Part 1:", grid_aligned_sqaures)

trees = {(i, j) for i in range(m) for j in range(n) if grid[i][j] == "#"}
rotated_squares = set()
for i1, j1 in trees:
    for i2, j2 in trees:
        if (i1, j1) == (i2, j2):
            continue
        delta_i = i2 - i1
        delta_j = j2 - j1
        i3 = i1 + delta_j
        j3 = j1 - delta_i
        i4 = i2 + delta_j
        j4 = j2 - delta_i
        if (i3, j3) in trees and (i4, j4) in trees:
            square = tuple(sorted([(i1, j1), (i2, j2), (i3, j3), (i4, j4)]))
            rotated_squares.add(square)
print("Part 2:", len(rotated_squares))
