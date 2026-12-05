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
    C = list(map(int, input().split()))

    l = 0
    memo = []
    while l < N:
        r = l + 1
        while r < N and C[l] == C[r]:
            r += 1
        memo.append([C[l], l, r-l])
        l = r

    idx = 0
    res = []
    for i in range(N):
        if (memo[idx][1] + memo[idx][2]) <= i:
            idx += 1
        tmp = INF
        if 0 < idx:
            tmp = min(tmp, abs(i - (memo[idx-1][1] + memo[idx-1][2] - 1)))
        if idx+1 < len(memo):
            tmp = min(tmp, abs(i - memo[idx+1][1]))
        res.append(tmp)
    
    print(*res)

if __name__ == '__main__':
    main()
