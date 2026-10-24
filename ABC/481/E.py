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
# i) x = 0 は普通に計算する O(N)
# ii) ある点を選んでそれを含まないような直線は、他のどの点とも重複しないように選べる
#     -> ある点に重複しないような直線がほかの点と重複してもそれ以外の選択肢が必ずありそう
# iii) 偏角ソートで並び替えできそう
# iv) 全部をy >= 0 に置き換えれば、それぞれの中点を選べばOK

def get_quadrant(x, y):
    if y > 0 or (y == 0 and x > 0):
        return 0
    return 1

def compare(A, B):
    ax, ay = A
    bx, by = B
    qa, qb = get_quadrant(ax, ay), get_quadrant(bx, by)
    if qa != qb:
        return qa - qb
    
    z = ay * bx - ax * by
    if z > 0:
        return 1
    elif z < 0:
        return -1
    else:
        return 0

def solve():
    N = int(input())
    points = [list(map(int, input().split())) for _ in range(N)]
    
    points.sort(key=cmp_to_key(compare))
    points *= 2

    res = 0
    r = 0
    for l in range(N):
        x, y = points[l]
        while r < l + N:
            rx, ry = points[r]
            if x * ry < y * rx:
                break
            r += 1
        res = max(res, r - l)
        if l == r:
            r += 1
    print(res)
            
# main
def main():
    # intput
    T = int(input())
    for _ in range(T):
        solve()

if __name__ == '__main__':
    main()