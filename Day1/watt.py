# corrected solution for both parts
def parse_input(path):
    with open(path, "r") as f:
        return [(line[0], int(line[1:])) for line in f.readlines()]

def crossings_during_rotation(start, direction, k):
    """Return how many times the dial equals 0 during this rotation (counts
    any click that lands on 0, including the final click if it does)."""
    if direction == 'R':
        # moving right (increasing): number of times we pass 99->0
        return (start + k) // 100
    else:  # 'L'
        # moving left (decreasing): we hit 0 at step t==start, start+100, ...
        if start == 0:
            # starting at 0 does not mean we've just "hit" 0 - we need full cycles
            return k // 100
        else:
            if k < start:
                return 0
            return (k - start) // 100 + 1

def final_position(start, direction, k):
    if direction == 'R':
        return (start + k) % 100
    else:
        return (start - k) % 100

def solve(path):
    moves = parse_input(path)
    dial = 50

    # Part 1: count times the dial is left pointing at 0 after a rotation
    part1_count = 0

    # Part 2: count times any click causes dial to point at 0 (during rotations or end)
    part2_count = 0

    for direction, k in moves:
        # how many times we hit 0 during the rotation (includes final landing)
        hits = crossings_during_rotation(dial, direction, k)
        part2_count += hits

        # update dial
        dial = final_position(dial, direction, k)

        # Part 1: count if we stop at 0 after this rotation
        if dial == 0:
            part1_count += 1

    return part1_count, part2_count

if __name__ == "__main__":
    p1, p2 = solve("input.txt")   # or "input.txt"
    print("Part 1 (stops at 0) :", p1)
    print("Part 2 (any click at 0):", p2)
