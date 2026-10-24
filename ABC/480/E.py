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

# 考察
# 気づき
# i) 19! >= 10**18 なので、最長の配列は [1, 2, 3, ..., 19] 
# ii) A = [1, 10**9+1, 2*10**9+1] だと　10**18 <= prod(A) なので、公差は最大でも10**9
# iii) |A| == 4 の場合、[1, 10**6+1, 2*10**6+1, 3*10**6+1] が prod(A) >= 10**18
#      -> DPで行けそう？
# iv) 総和の総乗はガンマ関数で行けるらしい
#     -> a0, d, n があればいい
#  -> 二分探索で行けそう O(a0の範囲 * 最大長 * 公差の探索)
#     公差は二分探索できるので O(log(sqrt(N)))


def prod(a0, d, n, N):
    ret = 1
    for _ in range(n):
        ret *= a0
        a0 += d
        if N < ret:
            return False
    return ret <= N


# main
def main():
    # intput
    N = int(input())

    res = 0
    for a0 in range(1, 10**6+1):
        if N < a0**3:
            break
        n = 3
        tmp = a0**3
        while tmp < N and n < 20:
            ok = 0
            ng = 10**9+1
            while ng - ok > 1:
                mi = (ok + ng) // 2
                if prod(a0, mi, n, N):
                    ok = mi
                else:
                    ng = mi
            res += ok
            n += 1
            tmp *= a0
    print(res)

if __name__ == '__main__':
    main()
