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

test  = """123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +  """

# UNCOMMENT TO TEST
# data = test

res = 0
def mul(a):
    if len(a) == 0:
        return 1
    else:
        return a[0] * mul(a[1:])

if int(puzzle_id) == 1:
    while data.count("  ") > 0:
        data = data.replace("  ", " ")
    grid = [[c for c in l.split(" ") if c != ""] for l in data.splitlines()]
    
    operations = grid[-1]
    grid = grid[:-1]
    for i in range(len(operations)):
        o = operations[i]
        values = [int(g[i]) for g in grid]

        if o == "+": res += sum(values)
        else: res += mul(values)

if int(puzzle_id) == 2:

    operation_line = data.splitlines()[-1]
    operations = [o for o in operation_line.replace(" ", "")] 
    lengths = []

    for o in operation_line:
        if o == " ":
            lengths[-1] += 1
        else:
            lengths.append(0)

    lengths[-1] += 1 
    
    offset = 0
    for i in range(len(operations)):
        o = operations[i]
        values = []
        for j in range(len(data.splitlines()) - 1):
            v = data.splitlines()[j][offset : offset + lengths[i]]
            values.append(v)
        offset += lengths[i] + 1

        values = [int("".join([v[j] for v in values])) for j in range(len(values[0])) ]       

        if o == "+": res += sum(values)
        else: res += mul(values)

print(res)