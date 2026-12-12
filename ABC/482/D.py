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
    N = int(input())
    X = list(map(int, input().split()))

    if N == 1:
        print(0)
        return
    
    for k in range(N):
        res = INF
        if 0 < k:
            res = min(res, max((X[k] - X[0])//2, (X[-1] - X[k-1])//2))
        if k < N-1:
            res = min(res, max((X[k+1] - X[0])//2, (X[-1] - X[k])//2))
        print(res)

if __name__ == '__main__':
    main()
