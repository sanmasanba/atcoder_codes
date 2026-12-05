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
    S = list(input().strip())

    R = N-1
    tmp = [0, 0, 0]
    while 5 < R and any(i == 0 for i in tmp):
        if S[R] == 'A':
            tmp[0] += 1
        elif S[R] == 'B':
            tmp[1] += 1
        else:
            tmp[2] += 1
        R -= 1
    if R < 5 or any(i == 0 for i in tmp):
        print(0)
        return

    L = 0
    tmp = [0, 0, 0]
    while L < R and any(i == 0 for i in tmp):
        if S[L] == 'A':
            tmp[0] += 1
        elif S[L] == 'B':
            tmp[1] += 1
        else:
            tmp[2] += 1
        L += 1
    if R < L or any(i == 0 for i in tmp):
        print(0)
        return

    res = 0
    tmp = [0, 0, 0]
    r = L
    for l in range(L, R+1):
        while r <= R and any(x == 0 for x in tmp):
            if S[r] == 'A':
                tmp[0] += 1
            elif S[r] == 'B':
                tmp[1] += 1
            else:
                tmp[2] += 1
            r += 1
        if all(0 < x for x in tmp):
            res += R - (r - 1) + 1
        if S[l] == 'A':
            tmp[0] -= 1
        elif S[l] == 'B':
            tmp[1] -= 1
        else:
            tmp[2] -= 1        
    print(res)

if __name__ == '__main__':
    main()
