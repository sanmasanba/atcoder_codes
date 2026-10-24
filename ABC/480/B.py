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
    N, M = map(int, input().split())
    S = [list(input().strip()) for _ in range(N)]
    T = [list(input().strip()) for _ in range(M)]

    res = [0] * N
    for t in T:
        tmp = -1
        for i, s in enumerate(S):
            if s == t:
                tmp = i
                break
        if tmp == -1:
            for i, s in enumerate(S):
                if len(s) != len(t):
                    continue
                diff = sum(tt != ss for tt, ss in zip(t, s))
                if diff == 1:
                    if tmp == -1:
                        tmp = i
                    else:
                        tmp = -1
                        break
        if 0 <= tmp < N:
            res[tmp] += 1

    print(*res, sep='\n')

if __name__ == '__main__':
    main()
