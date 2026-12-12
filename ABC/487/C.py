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
    A = [list(map(int, input().split())) for _ in range(N)]

    # BFS
    dist = [[INF]*N for _ in range(N)]
    dist[0][0] = 1
    queue = deque()
    queue.append((0, 0))
    d = [[-1, 0], [1, 0], [0, -1], [0, 1]]
    while queue:
        i, j = queue.popleft()
        turn = dist[i][j] % 2
        for (di, dj) in d:
            ni, nj = i + di, j + dj
            if not (0 <= ni < N and 0 <= nj < N):
                continue
            if (((turn == 1 and A[ni][nj] < A[i][j]) 
                or (turn == 0 and A[ni][nj] > A[i][j]))
                and dist[i][j] + 1 < dist[ni][nj]):
                dist[ni][nj] = dist[i][j] + 1
                queue.append((ni, nj))
    print(-1 if dist[-1][-1] == INF else dist[-1][-1])

if __name__ == '__main__':
    main()
