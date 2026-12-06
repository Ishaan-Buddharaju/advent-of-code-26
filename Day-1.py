'''
Day 1: Dusty Shed
Find the 3 most common ids from the ids of crates that the elves are searching for. 
They had lots of gizmos, appatratuses, and contraptions so these creates will have the gadgets. 
'''

import sys

def main():
    with open("./input/Day-1.txt", "r") as file:
        input = file.read()
        ids = [int(x.strip()) for x in input.splitlines()]
    freq = {}
    for id in ids:
        if id in freq:
            freq[id] += 1
        else: 
            freq[id] = 1

    ids = sorted(freq.items(), key= lambda x: x[1], reverse=True)
    assert(len(ids) >= 3)
    first = ids[0][0]
    second = ids[1][0]
    third = ids[2][0]
    print("Top 3 are " + str(first) + " , " + str(second) + " , " + str(third) ) 
    print("Multiplyed: " + str(first * second * third) + "\n")
    last = ids[-1][0]
    secondLast = ids[-2][0]
    thirdLast = ids[-3][0]
    print("Bottom 3 are " + str(last) + " , " + str(secondLast) + " , " + str(thirdLast) )
    print("Multiplyed: " + str(last * secondLast * thirdLast))


if __name__ == "__main__":
    main()
