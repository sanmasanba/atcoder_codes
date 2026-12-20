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
    # input
    N, M = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))

    C = [0]
    D = [0]
    for i, a in enumerate(A, start=1):
        C.append(C[-1] + a % MOD998)
        D.append(i * a % MOD998 + D[-1] % MOD998)

    res = 0
    for j in range(M):
        l, r = 0, j
        while l < N:
            e = (C[min(r, N)] - C[l]) % MOD998 * l % MOD998
            f = (D[min(r, N)] - D[l]) % MOD998
            res = (res + (f - e) * B[j]) % MOD998
            l, r = l + j + 1, r + j + 1
    print(res)

if __name__ == '__main__':
    main()
