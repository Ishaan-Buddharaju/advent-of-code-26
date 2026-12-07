'''
Day 2: Fulminating Farmland
Computing the robots travel distance
'''

def main():
    with open("./input/Day-2.txt", "r") as file:
        program = file.read().rstrip("\n")
    positions = {'r': 1,'v': 6,'b': 5,'g': 4,'y': 3,'o': 2} 
    cost = 1
    freq = {}
    for char in program:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1

        curr = cost % 6
        dist = -1
        if curr < positions[char]:
            dist = positions[char] - curr
        else:
            dist = positions[char] + 6 - curr
        cost += dist

    print("Total Distance: " + str(cost - 1))

    '''
    Part 2's rearrangement can be done greedily because the best choice is 
    always a repeat of the next furthest color. But how do I choose the next
    max distance without repeated searching on the array? 
    '''

    cost = 1
    rearrangement = ""
    for color in positions: # processes in declared order
        if color not in freq: 
            continue
        curr = cost % 6
        dist = -1
        if curr < positions[color]:
            dist = positions[color] - curr
        else:
            dist = positions[color] + 6 - curr 
        cost += dist + ((freq[color] - 1) * 6)
        rearrangement += color * freq[color] 
    print("Max Dist: " + str(cost - 1))
    print(rearrangement)

if __name__ == "__main__":
    main()
