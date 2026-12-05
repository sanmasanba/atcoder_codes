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


DataT = TypeVar('DataT')
LazyT = TypeVar('LazyT')

class LazySegmentTree(Generic[DataT, LazyT]):
    """
    区間作用を差し替えて使う軽量な遅延セグ木。区間は半開区間 [l, r)。
    ref: https://github.com/not522/ac-library-python/blob/master/atcoder/lazysegtree.py
    """
    def __init__(
        self,
        values: List[DataT],
        op: Callable[[DataT, DataT], DataT],
        e: DataT,
        mapping: Callable[[LazyT, DataT], DataT],
        composition: Callable[[LazyT, LazyT], LazyT],
        id_: LazyT,
    ) -> None:
        """
        values: 各要素の初期値
        op: 左右2つの区間データを結合する関数。結合律を満たす必要がある
        e: 空区間の値。opの単位元
        mapping: 作用fを区間データxに適用した結果を返す関数
        composition: 作用fをgの後に適用した合成作用を返す関数
        id_: 何もしない作用。lazyの単位元で、eとは異なることがある
        mapping(f, op(x, y)) == op(mapping(f, x), mapping(f, y)) が必要
        """
        self.n = len(values)
        self.size = 1 << (self.n - 1).bit_length() if self.n else 1
        self.log = self.size.bit_length() - 1
        self.op = op
        self.e = e
        self.mapping = mapping
        self.composition = composition
        self.id_ = id_
        self.data = [e] * (2 * self.size)
        self.lazy = [id_] * self.size
        self.data[self.size:self.size + self.n] = values
        for k in range(self.size - 1, 0, -1):
            self._update(k)

    def set(self, p: int, x: DataT) -> None:
        """p番目をxに更新する。"""
        self._push_path(p)
        k = self.size + p
        self.data[k] = x
        for i in range(1, self.log + 1):
            self._update(k >> i)

    def get(self, p: int) -> DataT:
        """p番目の値を返す。"""
        self._push_path(p)
        return self.data[self.size + p]

    def prod(self, l: int, r: int) -> DataT:
        """[l, r)の総積を返す。空区間はeを返す。"""
        if l == r:
            return self.e
        l += self.size
        r += self.size
        l0, r0 = l, r
        for i in range(self.log, 0, -1):
            if ((l >> i) << i) != l:
                self._push(l >> i)
            if ((r >> i) << i) != r:
                self._push((r - 1) >> i)
        sml, smr = self.e, self.e
        while l < r:
            if l & 1:
                sml = self.op(sml, self.data[l])
                l += 1
            if r & 1:
                r -= 1
                smr = self.op(self.data[r], smr)
            l >>= 1
            r >>= 1
        for i in range(1, self.log + 1):
            if ((l0 >> i) << i) != l0:
                self._update(l0 >> i)
            if ((r0 >> i) << i) != r0:
                self._update((r0 - 1) >> i)
        return self.op(sml, smr)

    def all_prod(self) -> DataT:
        return self.data[1]

    def max_right(self, l: int, pred: Callable[[DataT], bool]) -> int:
        """
        pred(prod(l, r))がTrueとなる最大のrをO(log N)で返す。
        
        Args:
            l: 探索開始位置（含む）。0 <= l <= n。nは元の配列の要素数。
            pred: 区間の集約値を受け取り、条件を満たすかをboolで返す関数。
        
        Returns:
            r（l <= r <= n）。[l, r)は条件を満たし、r < nなら[l, r + 1)は満たさない。
            [l, n)全体でTrueならn、最初の要素でFalseならl（空区間）を返す。
        
        Notes:
            pred(e) == True。同じ値への判定結果が変わらず、副作用を持たないこと。
            lを固定してrを増やすと、判定はTrueからFalseへ変わり、Trueに戻らないこと。
        
        Examples:
            S=(区間和, 要素数)、全要素が非負ならseg.max_right(l, lambda s: s[0] <= K)
        """
        assert 0 <= l <= self.n
        assert pred(self.e)
        if l == self.n:
            return self.n
        self._push_path(l)
        l += self.size
        value = self.e
        while True:
            while l % 2 == 0:
                l >>= 1
            nxt = self.op(value, self.data[l])
            if not pred(nxt):
                while l < self.size:
                    self._push(l)
                    l *= 2
                    nxt = self.op(value, self.data[l])
                    if pred(nxt):
                        value = nxt
                        l += 1
                return l - self.size
            value = nxt
            l += 1
            if (l & -l) == l:
                return self.n

    def min_left(self, r: int, pred: Callable[[DataT], bool]) -> int:
        """
        pred(prod(l, r))がTrueとなる最小のlをO(log N)で返す。
        
        Args:
            r: 探索終了位置（含まない）。0 <= r <= n。nは元の配列の要素数。
            pred: 区間の集約値を受け取り、条件を満たすかをboolで返す関数。
        
        Returns:
            l（0 <= l <= r）。[l, r)は条件を満たし、l > 0なら[l - 1, r)は満たさない。
            [0, r)全体でTrueなら0、直前の要素でFalseならr（空区間）を返す。
        
        Notes:
            pred(e) == True。同じ値への判定結果が変わらず、副作用を持たないこと。
            rを固定してlを減らすと、判定はTrueからFalseへ変わり、Trueに戻らないこと。
        
        Examples:
            S=(区間和, 要素数)、全要素が非負ならseg.min_left(r, lambda s: s[0] <= K)
        """
        assert 0 <= r <= self.n
        assert pred(self.e)
        if r == 0:
            return 0
        self._push_path(r - 1)
        r += self.size
        value = self.e
        while True:
            r -= 1
            while r > 1 and r % 2:
                r >>= 1
            nxt = self.op(self.data[r], value)
            if not pred(nxt):
                while r < self.size:
                    self._push(r)
                    r = 2 * r + 1
                    nxt = self.op(self.data[r], value)
                    if pred(nxt):
                        value = nxt
                        r -= 1
                return r + 1 - self.size
            value = nxt
            if (r & -r) == r:
                return 0

    def apply_point(self, p: int, f: LazyT) -> None:
        """p番目に作用fを適用する。"""
        self._push_path(p)
        k = self.size + p
        self.data[k] = self.mapping(f, self.data[k])
        for i in range(1, self.log + 1):
            self._update(k >> i)

    def apply(self, l: int, r: int, f: LazyT) -> None:
        """[l, r)の全要素に作用fを適用する。"""
        if l == r:
            return
        l += self.size
        r += self.size
        l0, r0 = l, r
        for i in range(self.log, 0, -1):
            if ((l >> i) << i) != l:
                self._push(l >> i)
            if ((r >> i) << i) != r:
                self._push((r - 1) >> i)
        while l < r:
            if l & 1:
                self._all_apply(l, f)
                l += 1
            if r & 1:
                r -= 1
                self._all_apply(r, f)
            l >>= 1
            r >>= 1
        for i in range(1, self.log + 1):
            if ((l0 >> i) << i) != l0:
                self._update(l0 >> i)
            if ((r0 >> i) << i) != r0:
                self._update((r0 - 1) >> i)

    def _update(self, k: int) -> None:
        self.data[k] = self.op(self.data[2 * k], self.data[2 * k + 1])

    def _all_apply(self, k: int, f: LazyT) -> None:
        self.data[k] = self.mapping(f, self.data[k])
        if k < self.size:
            self.lazy[k] = self.composition(f, self.lazy[k])

    def _push(self, k: int) -> None:
        f = self.lazy[k]
        if f == self.id_:
            return
        self._all_apply(2 * k, f)
        self._all_apply(2 * k + 1, f)
        self.lazy[k] = self.id_

    def _push_path(self, p: int) -> None:
        for i in range(self.log, 0, -1):
            self._push((self.size + p) >> i)


def seg_func(x, y):
    return x + y


# minをmaxに変える場合はseg_eも十分小さい値に変える
# S=区間min/max, F=加算値
def seg_op(a: int, b: int) -> int:
    return min(a, b)

def seg_mapping(f: int, x: int) -> int:
    return x + f

def seg_composition(f: int, g: int) -> int:
    return f + g

seg_e = 10**18
seg_id = 0


# main
def main():
    # intput
    N, Q = map(int, input().split())
    V = list(map(int, input().split()))

    sales = LazySegmentTree(V, seg_op, seg_e, seg_mapping, seg_composition, seg_id)
    on_sales = SegmentTree([1]*N, seg_func, 0)
    last_sales = SegmentTree([0]*N, seg_func, 0)

    for _ in range(Q):
        query = list(map(int, input().split()))
        if query[0] == 1:
            _, l, r, x = query
            sales.apply(l-1, r, x)
        elif query[0] == 2:
            _, p = query
            on_sales.update(p-1, 0)
            last_sales.update(p-1, sales.get(p-1))
        elif query[0] == 3:
            _, k = query
            idx = on_sales.max_right(0, lambda x: x < k) + 1
            print(last_sales.get(0, idx))

if __name__ == '__main__':
    main()
