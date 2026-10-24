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


def search_idx(idxs, x):
    ok = 0
    ng = len(idxs)
    while ng - ok > 1:
        mi = (ok + ng) // 2
        if idxs[mi] <= x:
            ok = mi
        else:
            ng = mi
    return ok


# main
def main():
    # intput
    N, Q = map(int, input().split())
    A = list(map(int, input().split()))
    # 単純な総和
    cumA = [0] + list(accumulate(A))
    # それぞれを圧縮
    cumB = [0] + list(accumulate(cumA[1:]))
    # idx 
    idxs = [0] + list(accumulate(range(1, N+1)))

    for _ in range(Q):
        L, R = map(lambda x: int(x)-1, input().split())
        lidx = search_idx(idxs, L)
        ridx = search_idx(idxs, R+1)
        # 足りない分を足す
        sumL = cumB[lidx] + cumA[L - idxs[lidx]]
        sumR = cumB[ridx] + cumA[R - idxs[ridx] + 1]
        print(sumR - sumL)

if __name__ == '__main__':
    main()
