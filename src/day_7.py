# SETUP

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

test  = """.......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
..............."""

# UNCOMMENT TO TEST
# data = test

res = 0

if int(puzzle_id) == 1: 
    lines = [[c for c in l] for l in data.splitlines()]
    positions = set(["".join(lines[0]).find("S")])

    for line in lines[1:]:
        
        new_positions = set([])

        for p in positions:
            broken = False
            if line[p] == "^":
                res += 1
                line[p] = "."
                if p != 0:
                    new_positions.add(p-1) 
                    broken = True

                if p < len(line) - 1:
                    new_positions.add(p+1) 
                    broken = True
                    
            if not broken: 
                new_positions.add(p)
        # print(len(new_positions.difference(positions)))
        # res += len([p for p in new_positions if p not in positions])
        positions = new_positions


if int(puzzle_id) == 2: 
    lines = [[c for c in l] for l in data.splitlines()]
    positions = [0 if l != "S" else 1 for l in lines[0]]

    for l, line in enumerate(lines[1:]):
        new_positions = [0] * len(line)
        
        for i in range(len(line)):
            if line[i] == "^":
                p = positions[i]
                positions[i] = 0
                positions[i-1] += p
                positions[i+1] += p
                
            
        print(positions)
    res = sum(positions)
print()
print(res)