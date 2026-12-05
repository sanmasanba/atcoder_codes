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

    # dp[i][j][k] := i体目の時、レベルがjのとき、倒した倒さなかった(k)での最小体力
    dp = [[INF, INF] for _ in range(N+1)]
    dp[0][0] = 0

    for _ in range(N):
        L, P = map(int, input().split())
        L -= 1
        ndp = [[INF, INF] for _ in range(N+1)]
        ndp[0][0] = 0
        for j in range(N):
            # 倒さないならレベルは変わらず体力を引き継ぐ
            ndp[j][0] = min(ndp[j][0], 
                                dp[j][0],
                                dp[j][1]
                                )
            # 倒す
            if L <= j:
                ndp[j+1][1] = min(
                    ndp[j+1][1],
                    dp[j][0] + P,
                    dp[j][1] + P
                )
        dp = ndp

    res = INF
    for d in dp:
        res = min(res, d[1])

    print(-1 if res == INF else res)

if __name__ == '__main__':
    main()
