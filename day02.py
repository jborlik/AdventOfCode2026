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

with open('day02.txt') as datafile:
    alldata = [x.strip() for x in datafile.readlines()]

testdata = [("obbvb",16),("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)]   # 
testdata2 = [('rybryb',32),("vrvbvg",33),("groovyyoyo",55), ("roygbvroygbvroygbv",103)]


thedata = testdata2[3][0]
thedata = alldata[0]

waypoints = "roygbv"


# ------------------------------------------------------------------------------------
#  Part 1
# ------------------------------------------------------------------------------------

def stepsToNext(c:str, start:str) -> int:
    ic = waypoints.index(c)
    istart = waypoints.index(start)
    if ic > istart:
        return ic - istart
    else:
        return len(waypoints) - istart + ic

def countProgram(program:str) -> int:
    start, steps = "r", 0
    for c in program:
        thesteps = stepsToNext(c, start)
        if DEBUG:
            print(f"{start}->{c} = {thesteps}")
        steps += thesteps
        start = c    
    return steps

if DOPART1:

    START = time.perf_counter()
    steps = countProgram(thedata)

    print(f"total steps={steps}")

    END = time.perf_counter()
    print(f"Time taken for part 1: {END - START} seconds")


# ------------------------------------------------------------------------------------
#  Part 2
# ------------------------------------------------------------------------------------

if DOPART2:
    START = time.perf_counter()

    counts = collections.Counter(thedata)
    order = "rvbgyo" #roygbv
    letters = [c*counts[c] for c in order]
    newprogram = "".join(letters)

    print("new program: ")
    print(newprogram)

    steps = countProgram(newprogram)
    print("steps = ",steps)



    END = time.perf_counter()
    print(f"Time taken for part 2: {END - START} seconds")