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

# 解説読み
# 区間[l, r] を右シフトしたときを考える
# A = [1, 1, 2, 2, 2]
# i) 左端が変わらない：A[l] == A[r]
#    [l, r] = [3, 5]
#    X = concat([1, 1], [2, 2, 2])
#    idx だと [5, 4, 3] だが、[3, 5, 4] でも [2, 2, 2]　なので
#    l を固定して、[l+1, r] をシフトしたことと同じ
# ii) 右端が変わらない：A[r-1] == A[r]
#    [l, r] = [2, 4]
#    X = concat([1], [2, 1, 2], [2])
#    idx だと [4, 2, 3] だが、[3, 2, 4] でも [2, 1, 2] なので
#    r を固定して、[l, r-1] をシフトしたのと同じ
# -> シフトしたときに意味のあるシフトは左右の両端が異なる連続部分列だけ

# main
def main():
    # intput
    N = int(input())
    A = list(map(int, input().split()))

    memo = [0]*(N+1)
    res = 1
    for i in range(N):
        if 0 < i and A[i-1] != A[i]: # ここが一致するとき、右端は変わらない
            res += i - memo[A[i]] # ここまででA[l] == A[r] となる分だけ減算
        memo[A[i]] += 1
    print(res)

if __name__ == '__main__':
    main()
