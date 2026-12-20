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


def mod_inverse(a, p):
    """フェルマーの小定理を使って逆元を求める

    Args:
        a(int): p の倍数でない整数
        p(int): 法となる素数

    Returns:
        int: a の法 p における逆元
    """
    return pow(a, p-2, p)


# main
def main():
    # intput
    N = int(input())
    P = list(map(lambda x: int(x)-1, input().split()))
    C = list(map(int, input().split()))
    D = list(map(int, input().split()))

    T = [[] for _ in range(N)]
    for i, p in enumerate(P, start=1):
        if 0 <= p:
            T[p].append(i)

    def nCk(ret, n, k):
        # ここは各ノードで一回ずつしかよばれないので、全体でO(sum(D))
        for kk in range(k):
            tmp = (n - kk) % MOD998 * mod_inverse(kk + 1, MOD998) % MOD998
            ret = (ret * tmp) % MOD998
        return ret

    seen = set()
    def dfs(cur):
        seen.add(cur)
        if not T[cur]:
            if C[cur] < D[cur]:
                return -INF, 0
            else:
                return C[cur] - D[cur], nCk(1, C[cur], D[cur])

        rem, ret = C[cur], 1
        for nxt in T[cur]:
            if nxt in seen:
                continue
            tmp_rem, tmp_ret = dfs(nxt)
            if tmp_rem < 0:
                return -INF, 0
            rem += tmp_rem
            ret = (ret * tmp_ret) % MOD998
        if rem < D[cur]:
            return -INF, 0
        ret = nCk(ret, rem, D[cur])
        return rem - D[cur], ret

    res = dfs(0)
    print(res[1])

if __name__ == '__main__':
    main()
