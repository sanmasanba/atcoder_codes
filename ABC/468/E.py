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

"""考察(1-indexed)
i) 寄与に分解する
res = sum{l=1..N}sum{r=l..N} f(l, r)
    = sum{l=1..N}sum{r=l..N}sum{i=l..r} A[i] / (r-l+1)
lとrの範囲は 1 <= l <= i, i <= r <= N なので、iを固定し順序を交換すると
res = sum{i=1..N}sum{l=1..i}sum{r=i..N} A[i] / (r - l + 1)
    = sum{i=1..N} A[i] * sum{l=1..i}sum{r=i..N} 1 / (r - l + 1)

ii) c[i] = sum{l=1..i}sum{r=i..N} 1 / (r - l + 1) を考える
c[i] = sum{l=1..i}sum{r=i..N} 1 / (r - l + 1) とする
N = 4 のとき、分母の分布は以下のようになる

     r
  \ 1 2 3 4
  1 1 2 3 4
l 2   1 2 3
  3     1 2
  4       1

N=4のとき、ciは以下のようになる
c[1] = 1/1 + 1/2 + 1/3 + 1/4
c[2] =       1/2 + 1/3 + 1/4 + 1/1 + 1/2 + 1/3
c[3] =             1/3 + 1/4 +     + 1/2 + 1/3 + 1/1 + 1/2
c[4] =                   1/4 +           + 1/3       + 1/2 + 1/1

ここで、c[1] = 1/1 + 1/2 + 1/3 + 1/4 とすると
c[i] = c[i-1] - sum{j=1..i-1} 1/j + sum{j=1..N-i+1} 1/j

iii) 式を整理する
逆元の累積和を H[k] = sum{i=1..k} 1/j とする
また、漸化式 C[1] = H[N], C[i] = C[i-1] - H[i-1] + H[N-i+1]

ans. res = sum{i=1..N} Ai * C[i]
"""

def mod_inverse(a, p):
    return pow(a, p-2, p)

# main
def main():
    # intput
    N = int(input())
    A = list(map(int, input().split()))
    
    memo = [mod_inverse(i, MOD998) for i in range(1, N+1)]
    cumsum = [memo[0]]
    for i in range(1, N):
        cumsum.append((cumsum[-1] + memo[i]) % MOD998)
    ci = cumsum[-1]
    res = 0
    for i in range(N):
        res = (res + (A[i] * ci) % MOD998) % MOD998
        ci = ((ci - cumsum[i]) % MOD998 + cumsum[N - 2 - i]) % MOD998
    print(res % MOD998)

if __name__ == '__main__':
    main()