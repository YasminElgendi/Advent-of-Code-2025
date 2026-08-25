#Read input function
def read_input(path):
    with open(path, "r") as f:
        return [(line[0], int(line[1:])) for line in f.readlines()]

def dial_position(start, direction, degree):
    if direction == 'R':
        return (start + degree) % 100
    else:
        return (start - degree) % 100


def crossings_during_rotation(start, direction, degree):
    """Return how many times the dial passes by 0 during this rotation including final click"""
    if direction == 'R':
        # moving right (increasing): number of times we pass 99->0
        return (start + degree) // 100
    else:  # 'L'
        # moving left (decreasing): we hit 0 at step t==start, start+100, ...
        if start == 0:
            # starting at 0 does not mean we've just "hit" 0 - we need full cycles
            return degree // 100
        else:
            if degree < start:
                return 0
            return (degree - start) // 100 + 1


directions = read_input("input.txt")
dial = 50

# Part 1: count times the dial is left pointing at 0 after a rotation
count1 = 0

# Part 2: count times any click causes dial to point at 0 (during rotations or end)
count2 = 0

for direction, degree in directions:
    # how many times we hit 0 during the rotation (includes final landing)
    zeroHits = crossings_during_rotation(dial, direction, degree)
    count2 += zeroHits

    # update dial
    dial = dial_position(dial, direction, degree)

    # Part 1: count if we stop at 0 after this rotation
    if dial == 0:
        count1 += 1

print(count1, count2)


#variable to count zeroes
Count = 0
dial = 50

# print((50-68)%100)

for direction in directions:
    if direction[0] == 'R':
        #plus
        rotations = (dial + direction[1]) // 100

        dial= (dial + direction[1]) % 100
        # of times it points to 0 during rotation
        if dial != 0:
            Count += rotations
        
        # print("dial=", dial, "rotations=", rotations )
        pass
    else:
        #minus
        if dial == 0: 
            rotations = abs((dial - direction[1])) // 100 
        else:
            rotations = abs((dial - direction[1]) // 100 )

        dial= (dial - direction[1]) % 100
        # of times it points to 0 during rotation
        if dial != 0:
            Count += rotations

        # print("dial=", dial, "rotations=", rotations)

    # of times it stops at 0
    Count+=1 if dial==0  else 0
    # print('count=',Count , '\n')

print(Count)

