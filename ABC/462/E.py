# library
from bisect import bisect, bisect_left, bisect_right
from collections import deque, Counter, defaultdict, namedtuple
import copy
from functools import lru_cache, cmp_to_key, reduce
from heapq import heappush, heappop
from itertools import permutations, combinations, accumulate
from math import ceil, floor, sqrt, pi, gcd, lcm, factorial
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
    A, B, X, Y = map(int, input().split())
    # i) (min(X, Y), min(X, Y))までは最小コストで移動できる
    # ii) そこからゴールまで詰める方法は固定
    # -> i) + ii) で答え
    X, Y = abs(X), abs(Y)
    mi = min(X, Y)
    res = min(2*mi*A, 2*mi*B)

    # iii) 移動回数は偶数 -> k=1とみなせる
    X -= mi
    Y -= mi
    if X > 0:
        res += min(A, 3*B)*(X - X//2) + min(3*A, B)*(X//2)
    else:
        res += min(A, 3*B)*(Y//2) + min(3*A, B)*(Y - Y//2)
    print(res)


# main
def main():
    # intput
    N = int(input())
    for _ in range(N):
        solve()

if __name__ == '__main__':
    main()