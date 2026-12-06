'''
Day 2: Fulminating Farmland
Computing the robots travel distance
'''

def main():
    with open("./input/Day-2.txt", "r") as file:
        program = file.read().rstrip("\n")
    positions = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}
    cost = 1
    for char in program:
        curr = cost % 6
        dist = -1
        if curr < positions[char]:
            dist = positions[char] - curr
        else:
            dist = positions[char] + 6 - curr
        cost += dist

    print("Total Distance: " + str(cost - 1))

if __name__ == "__main__":
    main()
