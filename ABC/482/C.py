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
    H, W, N, Q = map(int, input().split())
    R, C = map(list, zip(*[list(map(lambda x: int(x)-1, input().split())) for _ in range(N)]))

    T, X, Y = [], [], []
    r, c = set(R), set(C)
    for _ in range(Q):
        t, x, y = map(lambda x: int(x)-1, input().split())
        T.append(t)
        X.append(x)
        Y.append(y)
        if t == 0:
            r.add(x)
            r.add(y)
        else:
            c.add(x)
            c.add(y)

    rankR = {x: i for i, x in enumerate(sorted(r))}
    rankC = {x: i for i, x in enumerate(sorted(c))}

    tmpR = [0]*len(r)
    tmpC = [0]*len(c)
    for r, c in zip(R, C):
        tmpR[rankR[r]] += 1
        tmpC[rankC[c]] += 1
    cR = [0] + list(accumulate(tmpR))
    cC = [0] + list(accumulate(tmpC))

    for t, x, y in zip(T, X, Y):
        if t == 0:
            x, y = rankR[x], rankR[y]
            print(cR[y+1] - cR[x])
        else:
            x, y = rankC[x], rankC[y]
            print(cC[y+1] - cC[x])

if __name__ == '__main__':
    main()
