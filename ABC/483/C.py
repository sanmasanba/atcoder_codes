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

class SegmentTree:
    """結合則と単位元を持つ演算の区間集約。区間は [l, r)。"""
    # https://github.com/sanmasanba/atcoder_codes
    # 2026-10-16: 生成AIを使用して新規実装。
    def __init__(self, iter, func, ele):
        values = list(iter)
        self.n = len(values)
        self.func, self.ele = func, ele
        self.length = 1 << (max(1, self.n) - 1).bit_length()
        self.tree = [ele] * (2 * self.length)
        self.tree[self.length:self.length + self.n] = values
        for node in reversed(range(1, self.length)):
            self.tree[node] = func(self.tree[node * 2], self.tree[node * 2 + 1])

    def update(self, index, value):
        """位置 index を value に置換する。O(log N)。"""
        assert 0 <= index < self.n
        node = self.length + index
        self.tree[node] = value
        while node > 1:
            node //= 2
            self.tree[node] = self.func(self.tree[node * 2], self.tree[node * 2 + 1])

    def add(self, index, value):
        """位置 index に Python の + 演算で加算する。O(log N)。"""
        assert 0 <= index < self.n
        self.update(index, self.tree[self.length + index] + value)

    def get(self, l, r):
        """[l, r) を左から順に集約する。空区間は単位元。O(log N)。"""
        assert 0 <= l <= r <= self.n
        def collect(node, begin, end):
            if r <= begin or end <= l:
                return self.ele
            if l <= begin and end <= r:
                return self.tree[node]
            middle = (begin + end) // 2
            return self.func(collect(node * 2, begin, middle),
                             collect(node * 2 + 1, middle, end))
        return collect(1, 0, self.length)

    def max_right(self, l, pred):
        """pred(get(l, r)) を満たす最大の r。O(log N)。
        pred(ele) は True。r を増やすと True から False へ単調に変わること。
        pred は副作用を持たず、同じ値には同じ結果を返すこと。
        """
        assert 0 <= l <= self.n and pred(self.ele)
        value = self.ele
        def search(node, begin, end):
            nonlocal value
            if end <= l or self.n <= begin:
                return self.n
            if l <= begin:
                merged = self.func(value, self.tree[node])
                if pred(merged):
                    value = merged
                    return self.n
                if end - begin == 1:
                    return begin
            middle = (begin + end) // 2
            boundary = search(node * 2, begin, middle)
            if boundary != self.n:
                return boundary
            return search(node * 2 + 1, middle, end)
        return search(1, 0, self.length)

    def min_left(self, r, pred):
        """pred(get(l, r)) を満たす最小の l。O(log N)。
        pred(ele) は True。l を減らすと True から False へ単調に変わること。
        pred は副作用を持たず、同じ値には同じ結果を返すこと。
        """
        assert 0 <= r <= self.n and pred(self.ele)
        value = self.ele
        def search(node, begin, end):
            nonlocal value
            if r <= begin:
                return 0
            if end <= r:
                merged = self.func(self.tree[node], value)
                if pred(merged):
                    value = merged
                    return 0
                if end - begin == 1:
                    return end
            middle = (begin + end) // 2
            boundary = search(node * 2 + 1, middle, end)
            if boundary != 0:
                return boundary
            return search(node * 2, begin, middle)
        return search(1, 0, self.length)


def seg_func(x, y):
    return max(x, y)

# main
def main():
    # intput
    N, M = map(int, input().split())
    args = []
    tmp = [0] * N
    for _ in range(M):
        inp = list(map(lambda x: int(x)-1, input().split()))
        args.append(inp)
        tmp[inp[0]] += 1
    args.sort(reverse=True)            
    seg = SegmentTree(tmp, seg_func, -INF)

    pre_change = []
    for k in range(N):
        for origin, alter in pre_change:
            seg.add(origin, 1)
            seg.add(alter, -1)
            pre_change = []
        while args and args[-1][0] == k:
            origin, alter = args.pop()
            seg.add(origin, -1)
            seg.add(alter, 1)
            pre_change.append([origin, alter])
        ma = seg.get(0, N)
        print(seg.max_right(0, lambda x: x < ma) + 1)

if __name__ == '__main__':
    main()
