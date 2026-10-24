# The code below includes the template
# from https://github.com/sanmasanba/atcoder_codes

# library
from bisect import bisect, bisect_left, bisect_right
from collections import deque, Counter, defaultdict, namedtuple
import copy
from functools import lru_cache, cmp_to_key, reduce
from heapq import heappush, heappop
from itertools import permutations, combinations, accumulate
from math import ceil, floor, sqrt, isqrt, pi, gcd, lcm, factorial
from operator import mul
import re
import sys
from typing import Generic, Iterable, Iterator, NamedTuple, \
    List, Tuple, Dict, TypeVar, Optional, Any, Callable

# setting
sys.setrecursionlimit(10**6)
input = sys.stdin.readline
INF = float('inf')
T = TypeVar('T')
MOD998 = 998244353
MOD1e7 = 1000000007

# main
def main():
    # intput
    S = list(input().strip())
    T = list(input().strip())

    if S[0] == 'A':
        print('Yes' if T[0] == 'D' or S[1] == 'D' else 'No')
    elif S[1]== 'A':
        print('Yes' if T[1] == 'D' or S[0] == 'D' else 'No')
    elif T[1] == 'A':
        print('Yes' if T[0] == 'D' or S[1] == 'D' else 'No')
    else:
        print('Yes' if T[1] == 'D' or S[0] == 'D' else 'No')
            

if __name__ == '__main__':
    main()
