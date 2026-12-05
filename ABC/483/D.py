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
    A = list(map(int, input().split()))

    P = [0] + list(accumulate(A))

    pref_mi = [0] * (N + 1)
    pref_ma = [0] * (N + 1)
    suff_mi = [0] * (N + 1)
    suff_ma = [0] * (N + 1)
    mi, ma = 0, 0
    for i, p in enumerate(P):
        mi, ma = min(mi, p), max(ma, p)
        pref_mi[i] = mi
        pref_ma[i] = ma
    mi, ma = INF, -INF
    for i, p in enumerate(P[::-1]):
        mi, ma = min(mi, p), max(ma, p)
        suff_mi[N-i] = mi
        suff_ma[N-i] = ma

    res = pref_ma[N] - pref_mi[N] + 1

    for i, a in enumerate(A):
        lmi, lma = pref_mi[i], pref_ma[i]
        rmi, rma = suff_mi[i+1] - 2*a, suff_ma[i+1] - 2*a

        res = max(res, max(lma, rma) - min(lmi, rmi) + 1)
    print(res)

if __name__ == '__main__':
    main()
