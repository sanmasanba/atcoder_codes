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
    N, Q = map(int, input().split())

    memo = {}
    for _ in range(Q):
        l, r, x = map(int, input().split())
        if x not in memo:
            memo[x] = []
        memo[x].append([l-1, r-1])
    for k, v in memo.items():
        memo[k] = sorted(v)

    tmp = [0] * (N+1)
    for v in memo.values():
        prevR = -2
        for l, r in v:
            if prevR < l:
                tmp[prevR+1] -= 1
                tmp[l] += 1
            prevR = max(prevR, r)
        tmp[prevR+1] -= 1

    res = list(accumulate(tmp))
    print(*res[:-1])

if __name__ == '__main__':
    main()
