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

class BIT :
    # ref: https://tech.aru-zakki.com/binary-indexed-tree-python/
    def __init__(self, n) :
        self.size = n
        self.bit = [0] * (n + 1)

    def add(self, i, x) :
        i += 1
        while i <= self.size :
            self.bit[i] += x
            i += i & -i

    def sum(self, i) :
        i += 1
        s = 0
        while i > 0 :
            s += self.bit[i]
            i -= i & -i
        return s
    
    def range_sum(self, l, r) :
        return self.sum(r-1) - self.sum(l-1)

# 考察
# ref: https://drken1215.hatenablog.com/entry/2020/04/24/015400
# refより、問題は
# 「平均がk未満となるような部分列がK個以上あるか」に変形できる
#
# したがって、0 <= k <= 10**9 に関して二分探索をする
# count(x) を平均がx未満の部分列の数とする
# if coutn(x) < K: ok = x
# else: ng = x

# main
def main():
    # intput
    N, K = map(int, input().split())
    A = list(map(int, input().split()))

    ok = 0
    ng = 10**9+1
    while ng - ok > 1:
        mi = (ok + ng) // 2
        # i) 平均をxとして、累積和を取る
        c = [0]
        for i in range(N):
            c.append(c[-1] + (A[i] - mi))
        # ii) 座標圧縮
        X = sorted(set(c))
        rank = {x: i for i, x in enumerate(X)}
        c = [rank[x] for x in c]
        C = len(c)
        # iii) 平均がx未満 
        #      <=> cj - ci < 0
        #      <=> cj < ci
        bit = BIT(C)
        k = 0
        for cc in c:
            k += bit.range_sum(cc+1, C)
            bit.add(cc, 1)
        # 平均がxとなる組み合わせがK個未満ならOK
        if k < K:
            ok = mi
        else:
            ng = mi
    print(ok)

if __name__ == '__main__':
    main()
