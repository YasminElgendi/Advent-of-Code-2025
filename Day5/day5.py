#Read input function
def read_input(path):
    with open(path) as f:
        block_ranges, block_data = f.read().strip().split("\n\n")

    ranges = [tuple(map(int, r.split("-"))) for r in block_ranges.splitlines()]
    data   = [int(x) for x in block_data.splitlines()]

    return ranges, data


freshCount = 0
ranges, data = read_input("input.txt")

for id in data:
    for start, end in ranges:
        if start <= id <= end:
            freshCount += 1
            break

print("Fresh Count = ", freshCount)

# totalFreshID= []

# for start, end in ranges:
#     for i in range(start, end + 1):
#         totalFreshID.append(i)

# totalFreshID = set(totalFreshID)        

# print("Total Fresh Count = ", len(totalFreshID))
ranges.sort()  # sort by start

merged = []
curr_start, curr_end = ranges[0]

for start, end in ranges[1:]:
    if start <= curr_end:     # overlaps
        curr_end = max(curr_end, end)
    else:                     # no overlap, push old interval
        merged.append((curr_start, curr_end))
        curr_start, curr_end = start, end

# append the final interval
merged.append((curr_start, curr_end))

# count total fresh IDs
total_fresh = sum(end - start + 1 for start, end in merged)

print("Total Fresh Count =", total_fresh)