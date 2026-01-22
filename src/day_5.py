from math import ceil, floor, sqrt
import sys

# SETUP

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

test  = """4-6
2-8

1"""

# UNCOMMENT TO TEST
# data = test

res = 0

if int(puzzle_id) == 1:
    ranges = data.split("\n\n")[0].splitlines()
    items = data.split("\n\n")[1].splitlines()
    ranges.sort(key=lambda x: int(x.split("-")[0]))
    domain = []
    for r in ranges:
        start = int(r.split("-")[0])
        end = int(r.split("-")[1])

        for d in domain:
            if start < d[0] and end >= d[0]:
                d[0] = start
                d[1] = max(d[1], end)
                end = None
                start = None
                break
            
            if end > d[1] and start <= d[1]:
                d[1] = end
                d[0] = min(d[0], start)
                end = None
                start = None
                break
            
            if start >= d[0] and end <= d[1]:
                end = None
                start = None
                break

        if start and end:
            domain.append([start, end])
    
    # print(domain)
            
    for i in items:
        for d in domain:
            if d[0] < int(i) and int(i) < d[1]: 
                res += 1
                break
                

if int(puzzle_id) == 2:
    ranges = data.split("\n\n")[0].splitlines()
    items = data.split("\n\n")[1].splitlines()
    ranges.sort(key=lambda x: int(x.split("-")[0]))
    domain = []
    for r in ranges:
        start = int(r.split("-")[0])
        end = int(r.split("-")[1])

        for d in domain:
            if start < d[0] and end >= d[0]:
                d[0] = start
                d[1] = max(d[1], end)
                end = None
                start = None
                break
            
            if end > d[1] and start <= d[1]:
                d[1] = end
                d[0] = min(d[0], start)
                end = None
                start = None
                break

            if start >= d[0] and end <= d[1]:
                end = None
                start = None
                break

        if start and end:
            domain.append([start, end])
    domain = [d for d in set([(d[0], d[1]) for d in domain])]
    domain.sort(key=lambda x: x[0]) 
    for d in domain: print(d)     
    for d in domain:
        res += d[1] - d[0] + 1
                
print(res)