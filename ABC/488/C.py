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

    cumsum = [0]
    for s in S:
        cumsum.append(cumsum[-1] + (s == '1'))
    cnt = cumsum[-1]

    if N == cnt:
        print(0)
        return
    res = N
    for i in range(N - cnt + 1):
        res = min(res, cnt - (cumsum[i+cnt] - cumsum[i]))
    print(res)

if __name__ == '__main__':
    main()
