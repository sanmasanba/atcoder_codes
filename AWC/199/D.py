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

def cumsum2d(a:List[T]) -> List[T]:
    h, w = len(a), len(a[0])
    tmp = [[0] * (w+1) for _ in range(h+1)]
    for i in range(h):
        for j in range(w):
            tmp[i+1][j+1] = (
                tmp[i+1][j]
                + tmp[i][j+1]
                - tmp[i][j]
                + a[i][j]
                )
    return tmp


def comp(A):
    X = sorted(set(A))
    enc = {x: i for i, x in enumerate(X)}
    dec = {i: x for i, x in enumerate(X)}
    A = [enc[x] for x in A]
    return enc, dec


# main
def main():
    # intput
    N, W, H = map(int, input().split())
    X, Y = map(list, zip(*[list(map(int, input().split())) for _ in range(N)]))
    x_cnt, y_cnt = len(set(X)), len(set(Y))
    fields = [[0]*y_cnt for _ in range(x_cnt)]
    x_enc, x_dec = comp(X)
    y_enc, y_dec = comp(Y)

    for x, y in zip(X, Y):
        fields[x_enc[x]][y_enc[y]] += 1
    c = cumsum2d(fields)

    res = 0
    x_end= 0
    for x_start in range(x_cnt):
        while x_end < x_cnt and x_dec[x_end] <= x_dec[x_start] + W:
            x_end += 1
        y_end = 0
        for y_start in range(y_cnt):
            while y_end < y_cnt and y_dec[y_end] <= y_dec[y_start] + H:
                y_end += 1
            res = max(res,
                      c[x_end][y_end]
                      - c[x_end][y_start]
                      - c[x_start][y_end]
                      + c[x_start][y_start])
    print(res)

if __name__ == '__main__':
    main()
