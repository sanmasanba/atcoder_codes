# library
from bisect import bisect, bisect_left, bisect_right
from collections import deque, Counter, defaultdict, namedtuple
import copy
from functools import lru_cache, cmp_to_key, reduce
from heapq import heappush, heappop
from itertools import permutations, combinations, accumulate
from math import ceil, floor, sqrt, pi, gcd, lcm, factorial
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
    G = [[] for _ in range(N)]
    for _ in range(M):
        a, b = map(lambda x: int(x)-1, input().split())
        G[a].append(b)
        G[b].append(a)

    dist = [-1] * N
    prev = [-1] * N
    dist[0] = 0

    def output(cur, t):
        res = []
        while cur != -1:
            res.append(cur+1)
            if cur == t:
                return res
            cur = prev[cur]
        return res

    seen = set()
    def dfs(cur):
        seen.add(cur)
        for nxt in G[cur]:
            if dist[nxt] == -1:
                dist[nxt] = (dist[cur] + 1) % 2
                prev[nxt] = cur
                if (res := dfs(nxt)):
                    return res
            elif dist[cur] == dist[nxt]:
                return output(cur, nxt)
        seen.discard(cur)
        return []

    res = dfs(0)
    if res:
        print(len(res))
        print(*res)
    else:
        print(-1)

# main
def main():
    # intput
    T = int(input())
    for _ in range(T):
        solve()

if __name__ == '__main__':
    main()
