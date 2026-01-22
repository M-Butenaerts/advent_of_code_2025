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

test  = """987654321111111
811111111111119
234234234234278
818181911112111"""

# UNCOMMENT TO TEST
# data = test

res = 0
if int(puzzle_id) == 1:
    for line in data.splitlines():
        b1 = str(max([int(c) for c in line[:-1]]))
        i = line.find(b1)
        b2 = str(max([int(c) for c in line[i+1:]]))
        res += int(b1+b2)

if int(puzzle_id) == 2:
    n = 12
    def best_b(line):
        b =  max([int(c) for c in line])
        i = line.find(str(b))
        return b, i+1
    for line in data.splitlines():
        
        batteries = ""
        b_i = 0
        main_i = 0
        for i in range(n):

            b, b_i = best_b(line[main_i:len(line)-(n-i-1)])
            main_i += b_i
            batteries += str(b)
        res += int(batteries)
        
        
print(res)