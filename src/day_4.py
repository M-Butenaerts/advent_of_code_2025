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

test  = """..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@."""

# UNCOMMENT TO TEST
# data = test

res = 0
MAX_X = len(data.splitlines()[-1])
MAX_Y = len(data.splitlines())
FIELD = [[c for c in l] for l in data.splitlines()]

def find_paper(i, j):
    count = 0
    if i > 0:
        count += FIELD[j][i-1] == "@"
        if j > 0:    
            count += FIELD[j-1][i-1] == "@"
        if j < MAX_Y - 1:
            count += FIELD[j+1][i-1] == "@"
    
    if i < MAX_X - 1:
        count += FIELD[j][i+1] == "@"
        if j > 0:    
            count += FIELD[j-1][i+1] == "@"
        if j < MAX_Y - 1:
            count += FIELD[j+1][i+1] == "@"
    if j > 0:    
        count += FIELD[j-1][i] == "@"
    if j < MAX_Y - 1:
        count += FIELD[j+1][i] == "@"
    # print(f"{(i,j)} -> {count}")
    return count
    
     

if int(puzzle_id) == 1:
    for j in range(len(FIELD)):
        for i in range(len(FIELD[j])):
            if find_paper(i, j) < 4 and FIELD[j][i] == "@":
                res += 1

if int(puzzle_id) == 2:
    def run():    
        global res
        status = False
        for j in range(len(FIELD)):
            for i in range(len(FIELD[j])):
                if find_paper(i, j) < 4 and FIELD[j][i] == "@":
                  res += 1
                  FIELD[j][i] = "."
                  status = True
        return status
    
    while run(): pass

print(res)