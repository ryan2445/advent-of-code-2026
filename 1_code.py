from collections import Counter

# arg_parser = argparse.ArgumentParser()
# arg_parser.add_argument("-p", "--part", type=int, default=1)
# args = arg_parser.parse_args()

nums = []
with open("1_input.txt") as file:
    for line in file:
        nums.append(int(line.strip()))

counts = Counter(nums)
counts_sorted = sorted((count, num) for num, count in counts.items())

print("Part 1:", counts_sorted[-1][1] * counts_sorted[-2][1] * counts_sorted[-3][1])
print("Part 2:", counts_sorted[0][1] * counts_sorted[1][1] * counts_sorted[2][1])
