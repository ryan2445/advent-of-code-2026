barcodes = []
with open("4_input.txt") as file:
    for line in file:
        barcodes.append(line.strip())


def solve(window, barcode):
    for i in range(0, len(barcode), window):
        for j in range(i, i + window):
            if j >= len(barcode) or j - window < 0:
                break
            if barcode[j] == "?" and barcode[j - window] != "?":
                barcode[j] = barcode[j - window]
            elif barcode[j] != "?" and barcode[j - window] == "?":
                barcode[j - window] = barcode[j]
            elif barcode[j] != barcode[j - window]:
                return False
    return True


def instructions(barcode):
    for window in range(1, len(barcode) + 1):
        if solve(window, list(barcode)):
            return window
    return float("inf")


print("Part 1:", sum(instructions(barcode) for barcode in barcodes))
print("Part 2:", instructions("".join(barcodes)))
