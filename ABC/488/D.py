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


# ダブリングの参考
# ref: https://note.com/mogobon/n/n43a442d628c1

# main
def main():
    # intput
    N = int(input())
    P = list(map(lambda x: int(x)-1, input().split()))

    dp = [[0]*N for _ in range(65)]
    for i in range(N):
        dp[0][i] = P[i]

    for i in range(64):
        for j in range(N):
            dp[i+1][j] = dp[i][dp[i][j]]
        
    cnt = Counter(dp[-1])
    res = 0
    for v in cnt.values():
        res += (v*(v-1))//2
    print(res)

if __name__ == '__main__':
    main()
