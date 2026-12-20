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
    UV = set([(i, i) for i in range(N)])
    for _ in range(M):
        u, v = map(lambda x: int(x)-1, input().split())
        UV.add((u, v))
    W = int(input())
    S = [list(input().strip()) for _ in range(N)]

    dp = [False]*N
    for i, s in enumerate(S):
        dp[i] = s[0] == 'o'

    G = defaultdict(set)
    nodes = set()
    for i in range(W):
        ndp = [False]*N
        for u, v in UV:
            if dp[v] and S[u][(i+1)%W] == 'o':
                ndp[u] = True
                G[v + i*N].add(u + (i+1)%W*N)
                nodes.add(v + i*N)
                nodes.add(u + (i+1)%W*N)
            if dp[u] and S[v][(i+1)%W] == 'o':
                ndp[v] = True
                G[u + i*N].add(v + (i+1)%W*N)
                nodes.add(u + i*N)
                nodes.add(v + (i+1)%W*N)
        dp = ndp

    # topo_sort
    topo_sort = []
    deq = deque()
    ind = [0]*(N*W)
    K = N*W
    # 入次数を求める
    for v in range(K):
        for nv in G[v]:
            ind[nv] += 1
    # 入次数が0の頂点を列挙
    for v in range(K):
        if ind[v] == 0:
            deq.append(v)
    # 入次数が0の頂点から積んでいく
    while deq:
        v = deq.popleft()
        topo_sort.append(v+1)
        for nv in G[v]:
            ind[nv] -= 1
            if ind[nv] == 0:
                deq.append(nv)
    if len(topo_sort) != len(G):
        print('Yes')
        return
    print('No')

# main
def main():
    # intput
    T = int(input())
    for _ in range(T):
        solve()

if __name__ == '__main__':
    main()
