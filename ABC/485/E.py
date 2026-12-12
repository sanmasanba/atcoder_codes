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
    G = [[] for _ in range(N)]
    for _ in range(M):
        s, g, c = map(int, input().split())
        G[s-1].append((g-1, c))
    
    seen = [set() for _ in range(N)]
    seen[0].add(-1)
    # (cur, prev_color, dist)
    q = deque([(0, -1, 0)])

    while q:
        cur, prev, dist = q.popleft()
        if cur == N-1:
            print(dist)
            return

        for nxt, c in G[cur]:
            # 今見ているルートが違反
            if c == prev:
                continue

            # すでに２色確保済みならスルー
            if len(seen[nxt]) == 2:
                continue

            # 記録済みと被るならスルー
            if c in seen[nxt]:
                continue

            seen[nxt].add(c)
            q.append((nxt, c, dist+1))

    print(-1)

if __name__ == '__main__':
    main()
