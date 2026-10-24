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
    N, K, T = map(int, input().split())
    A = list(map(int, input().split()))
    A.sort()

    res = 0
    if A[0] != 0:
        res += 1
        A = [0] + A
    
    t = 0
    for a in A:
        if T < a:
            break
        if t < a:
            tmp = ((min(a, T) - t) + K - 1)//K
            res += tmp
            t += tmp * K
        t = max(t, a + K)
            
    if t < T:
        tmp = ((T - t) + K - 1)//K
        res += tmp

    print(res)

if __name__ == '__main__':
    main()
