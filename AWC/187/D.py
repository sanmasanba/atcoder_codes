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
    N, C = map(int, input().split())
    A = list(map(int, input().split()))

    if N == 1:
        print(max(0, A[0]))
        return

    dp = [[0]*2 for _ in range(N+1)]
    dp[1][1] = A[0]

    for i in range(1, N):
        dp[i+1][0] = max(dp[i][0], dp[i][1])
        dp[i+1][1] = max(dp[i][0] + A[i], dp[i][1] + A[i] + C)

    print(max(dp[-1]))

if __name__ == '__main__':
    main()
