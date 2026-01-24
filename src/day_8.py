# SETUP

from math import sqrt
import sys


puzzle_id = None
filename = None

try:
        
    puzzle_id = sys.argv[1]
    filename = sys.argv[2]

except:
    print("invalid command. See documentation")
    exit()

data = None 


try:
    with open(filename, "r") as f:
        data = f.read()

except:

    print("file not found. See documentation")
    exit()

# SOLUTION

test  = """162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689"""

# UNCOMMENT TO TEST
# data = test

res = 0

if int(puzzle_id) == 1: 
    
    def distance(c1, c2): 
        min_distance = 10000000
        for c in c1:
            for d in c2:
                min_distance = min(min_distance, sqrt(float(pow(c[0] - d[0], 2) + pow(c[1] - d[1], 2) + pow(c[2] - d[2], 2))))
        return min_distance

    n_connections = 999
    coords = [(int(d.split(",")[0]), int(d.split(",")[1]), int(d.split(",")[2])) for d in data.splitlines()]
    circuits = [[c] for c in coords]
    while min([len(c) for c in circuits]) == 1:
        print([len(c) for c in circuits].count(1))
        min_c1 = None
        min_c2 = None
        min_distance = 10000000
    
        for j in range(len(circuits)):
            c1 = circuits[j]
            
            for k in range(j+1, len(circuits)):
                c2 = circuits[k]
                dist = distance(c1, c2)
                if dist < min_distance:
                    min_distance = dist
                    min_c1 = c1 
                    min_c2 = c2 
        new_c = min_c1 + min_c2
        circuits.remove(min_c1)
        circuits.remove(min_c2)
        circuits.append(new_c)
    
    lengths = [len(c) for c in circuits]
    lengths.sort(reverse=True)
    print(lengths)
    res = lengths[0] * lengths[1] * lengths[2]

if int(puzzle_id) == 2: 
    pass

print()
print(res)