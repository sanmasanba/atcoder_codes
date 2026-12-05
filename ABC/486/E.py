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


def solve():
    N, M = map(int, input().split())
    # 重みごとに辺を入れる
    tmp = defaultdict(list)
    for i in range(M):
        s, g, weight = map(int, input().split())
        tmp[weight].append((s-1, g-1))

    # 辺の重みでソート
    G = []
    for k in sorted(tmp.keys()):
        G.append([k, tmp[k]])

    # 重みの小さい順にDPすることで、それより小さい辺はすべて使ったことになる
    dp = [0] * N
    for c, xys in G:
        update = defaultdict(int)
        for x, y in xys:
            update[x] = max(update[x], dp[y] + c)
            update[y] = max(update[y], dp[x] + c)
        for x, v in update.items():
            dp[x] = max(dp[x], v)

    print(max(dp))

# main
def main():
    # intput
    for _ in range(int(input())):
        solve()

if __name__ == '__main__':
    main()
