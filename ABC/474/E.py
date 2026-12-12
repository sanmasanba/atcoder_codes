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


def solve():
    N = int(input())
    A, B = map(list, zip(*[list(map(int, input().split())) for _ in range(N)]))

    # チケットを増やすならこの商品
    miA = min(A)
    # 価格差でソート
    diff = sorted([b - a for a, b in zip(A, B)])

    # 全部そのままで買うのが最高値
    res = sum(A)
    cur = sum(A)
    for k in range(1, N+1):
        # 価格差が大きい商品をk番目まで買う
        cur += diff[k - 1]
        # 足りない分のチケットは最安値を買う
        res = min(res, cur + max(0, 2 * k - N) * miA)
    print(res)

# main
def main():
    # intput
    T = int(input())
    for _ in range(T):
        solve()

if __name__ == '__main__':
    main()
