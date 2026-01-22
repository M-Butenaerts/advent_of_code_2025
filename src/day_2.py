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

test  = """11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"""

# UNCOMMENT TO TEST
data = test

res = 0
if int(puzzle_id) == 1:
    for line in data.split(","):
        start = int(line.split("-")[0]) 
        end = int(line.split("-")[1])

        for i in range(end - start + 1):
            id_ = str(start + i)
            if len(id_) % 2 == 0 and id_[:int(len(id_)/2)] == id_[int(len(id_)/2):]: res += int(id_)
                


if int(puzzle_id) == 2:
    pass
print(res)