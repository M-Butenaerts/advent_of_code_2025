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

test  = """7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3"""

# UNCOMMENT TO TEST
# data = stest

res = 0

if int(puzzle_id) == 1: 
    def area(p1, p2):
        base = abs(p1[0] - p2[0]) + 1
        height = abs(p1[1] - p2[1]) + 1
        return base * height

    points = [(int(d.split(",")[0]), int(d.split(",")[1])) for d in data.splitlines()]
    
    for i in range(len(points)):
        for j in range(i+1, len(points)):
            res = max(res, area(points[i], points[j]))

if int(puzzle_id) == 2: 
    def area(p1, p2):
        base = abs(p1[0] - p2[0]) + 1
        height = abs(p1[1] - p2[1]) + 1
        return base * height

    def check_area(borders, p1, p2): 
        max_x = max(p1[0], p2[0])
        max_y = max(p1[1], p2[1])
        min_x = min(p1[0], p2[0])
        min_y = min(p1[1], p2[1])

        for i in range(min_y + 1, max_y):
            for j in range(min_x + 1, max_x):
                if (j, i) in borders: return False
        
        return True

    points = [(int(d.split(",")[0]), int(d.split(",")[1])) for d in data.splitlines()]
    width = max([p[0] for p in points])
    height = max([p[1] for p in points])

    borders = set([p for p in points])
    
    for i in range(len(points)):
        for j in range(i+1, len(points)):
            p1 = points[i]
            p2 = points[j]
            
            if p1[0] == p2[0]:
                for k in range(min(p1[1], p2[1]), max(p1[1], p2[1])):
                    borders.add((p1[0], k))
            
            elif p1[1] == p2[1]:
                for k in range(min(p1[0], p2[0]), max(p1[0], p2[0])):
                    borders.add((k, p1[1]))
            
    max_x = max([b[0] for b in borders]) + 2
    max_y = max([b[1] for b in borders]) + 2
    print(len(borders))    
    # grid = [["." for _ in range(max_x)] for _ in range(max_y)]
    # for i, j in borders:
    #     grid[j][i] = "X"
    # for g in grid: print(g)

    for i in range(len(points)):
        # print(i)
        for j in range(i+1, len(points)):
            if check_area(borders, points[i], points[j]):
                # print((points[i], points[j]))
                # print(area(points[i], points[j]))

                res = max(res, area(points[i], points[j]))
                print(res)
    # for g in grid: print(g)

print()
print(res)