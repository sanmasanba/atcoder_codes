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
    S = [tuple(map(int, input().split())) for _ in range(N)]
    T = [tuple(map(int, input().split())) for _ in range(M)]
    S.sort()
    T.sort()

    if M < N:
        print(-1)
        return

    d1 = [T[0][0] - S[0][0], T[0][1] - S[0][1]]
    d2 = [T[-1][0] - S[-1][0], T[-1][1] - S[-1][1]]

    U, V = set(), set(T)
    for s in S:
        U.add((s[0] + d1[0], s[1] + d1[1]))
        U.add((s[0] + d2[0], s[1] + d2[1]))
    if U == V:
        print(2)
        print(*d1)
        print(*d2)
    else:
        print(-1)

if __name__ == '__main__':
    main()
