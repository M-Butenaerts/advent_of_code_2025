from math import floor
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

test  = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82"""

# UNCOMMENT TO TEST
# data = test

res = 0
if int(puzzle_id) == 1:
    dial = 50
    for line in data.splitlines():
        turn = int(line[1:])
        if line[0] == "L":
            dial -= turn
        else:
            dial += turn
        
        if dial%100 == 0: res += 1 
    

if int(puzzle_id) == 2:
    dial = 50
    for line in data.splitlines():
        turn = int(line[1:])
        
        if line[0] == "L":
            for i in range(turn):
                dial -= 1
                dial = dial % 100
                if (dial) == 0: res += 1
        else:
            for i in range(turn):
                dial += 1
                dial = dial % 100
                if (dial) == 0: res += 1
print(res)