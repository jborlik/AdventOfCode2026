#import itertools
#import numpy as np
#import copy
#import re   # r = re.compile(r'xxx'), m = r.match(str), print(m[1])
import collections  # including deque and Counter
#import math
import time
#import pprint
#from dataclasses import dataclass, field

DOPART1 = True
DOPART2 = True
DEBUG = True

with open('day01.txt') as datafile:
    alldata = [int(x.strip()) for x in datafile.readlines()]

testdata = [int(x.strip()) for x in """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""".splitlines()]   # 


thedata = testdata
thedata = alldata



# ------------------------------------------------------------------------------------
#  Part 1
# ------------------------------------------------------------------------------------

counter = collections.Counter(thedata)

if DOPART1:

    START = time.perf_counter()


    most = counter.most_common(3)
    print("Most common:")
    print(most)
    value = most[0][0]*most[1][0]*most[2][0]
    print(value)


    END = time.perf_counter()
    print(f"Time taken for part 1: {END - START} seconds")


# ------------------------------------------------------------------------------------
#  Part 2
# ------------------------------------------------------------------------------------

if DOPART2:
    START = time.perf_counter()

    least =  counter.most_common()[:-4:-1]
    print("Least common:")
    print(least)
    value = least[0][0]*least[1][0]*least[2][0]
    print(value)



    END = time.perf_counter()
    print(f"Time taken for part 2: {END - START} seconds")