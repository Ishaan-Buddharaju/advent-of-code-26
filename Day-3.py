'''
Day 3: Foggy Forest
Collecting petrichor by identifying the number of square tree patterns
in the forest map. 
'''

def main():
    forestMap = []
    with open("./input/Day-3.txt", "r") as file:
        for line in file:
            forestMap.append(list(line.strip()))


    '''
    Each Square must have a top left tree.
    Choose each top left tree then check evey posisble square within the map range. 
    '''
    m = len(forestMap)
    n = len(forestMap[0])

    squares = 0
    for i in range(m - 1):
        for j in range(n - 1):
            if forestMap[i][j] == '#':
                for k in range(1, min(m, n)):
                    if i + k < m and j + k < n: # This square search is in range
                        if (forestMap[i][j + k] == '#' and
                            forestMap[i + k][j] == '#' and
                            forestMap[i + k][j + k] == '#'
                            ):
                            squares += 1
                    else: 
                        break
    print(str(squares) + " " + "square(s) found")


if __name__ == "__main__":
    main()
