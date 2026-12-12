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
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))

    G = [{} for _ in range(N+1)]
    for i in range(N):
        G[i][(i+1)%N] = A[i]
        G[(i+1)%N][i] = A[i]
        G[i][N] = B[i]
        G[N][i] = B[i]

    # 中心通らない
    cumsum = [0] + list(accumulate(A + A))
    
    # 中心通る
    dist = [INF] * (N+1)
    dist[N] = 0
    q = [(0, N)]
    while q:
        d, cur = heappop(q)
        if dist[cur] < d:
            continue
        for nxt, w in G[cur].items():
            tmp = dist[cur] + w
            if tmp < dist[nxt]:
                dist[nxt] = tmp
                heappush(q, (tmp, nxt))

    for _ in range(Q):
        S, T = map(lambda x: int(x)-1, input().split())
        if T == N:
            print(dist[S])
            continue
        # 左回りと右回り
        tmp1 = cumsum[T] - cumsum[S]
        tmp2 = cumsum[N+S] - cumsum[T]
        # N+1 -> S と N+1 -> T で中心をとおる最短経路
        tmp3 = dist[S] + dist[T]
        print(min(tmp1, tmp2, tmp3))

if __name__ == '__main__':
    main()
