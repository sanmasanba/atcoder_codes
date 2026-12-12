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
    Q = [tuple(map(int, input().split())) for _ in range(M)]

    # i) 少なくともxかyのどちらかが決勝 -> xが決勝 + yが決勝 - xとyが決勝
    f1, f2 = defaultdict(int), defaultdict(int)
    # 最初のペアは少なくとも１戦目のじょうけんを満たす
    a, b = Q[0]
    for xx, yy in Q:
        f1[xx] += 1
        f1[yy] += 1
        f2[(xx, yy)] += 1

    res = set()
    # ii) 候補xに対して、すべての要素cを調べる
    #     このとき、(x, c)に関して、S(x) + S(c) - S((x, c)) はちょうどM
    def solve(x):
        for y in range(1, N+1):
            if x == y:
                continue
            cand = (min(x, y), max(x, y))
            if f1[x] + f1[y] - f2[cand] == M:
                res.add(cand)
    solve(a)
    solve(b)
    print(len(res))

if __name__ == '__main__':
    main()
