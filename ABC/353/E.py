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
    S = list(map(lambda x: x.strip(), input().split()))
    S.sort()

    res = 0
    for i in range(N):
        ng, ok = -1, i
        for j in range(len(S[i])):
            while ok - ng > 1:
                mi = (ok + ng) // 2
                if len(S[mi]) <= j or S[mi][j] != S[i][j]:
                    ng = mi
                else:
                    ok = mi
            res += i - ok
            ng, ok = ok - 1, i
    print(res)

if __name__ == '__main__':
    main()
