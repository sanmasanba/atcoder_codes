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
# i) 「A, B, C の出現数が相異なる」を包除原理で求める
# それぞれの出現数が相異なる <-> 全組-ABが等しい-BCが等しい-CAが等しい+2*ABCが等しい
# ii) 二つが等しい場合を考える
#     それぞれの文字の登場数を累積和で記録する(=cA, cB, cC)
#     ある区間で二つの文字の出現回数が等しいということは以下の式で表せる(A, Bの場合)
#     cA[r] - cA[l] = cB[r] - cB[l]
#     <-> cA[r] - cB[r] = cA[l] - cB[l]
#     したがって、i番目について d = cA[i] - cB[i] としたときに
#     0 <= j < i なる cA[j] - cB[j] の出現回数で同じ出現数を評価できる
#     これは、評価後にメモしておくことでO(1)で計算可能
# iii) 

# main
def main():
    # intput
    N = int(input())
    S = list(input().strip())
    cumsumA = [1 if S[0] == 'A' else 0]
    cumsumB = [1 if S[0] == 'B' else 0]
    cumsumC = [1 if S[0] == 'C' else 0]
    for s in S[1:]:
        cumsumA.append(cumsumA[-1] + (1 if s == 'A' else 0))
        cumsumB.append(cumsumB[-1] + (1 if s == 'B' else 0))
        cumsumC.append(cumsumC[-1] + (1 if s == 'C' else 0))

    AB = defaultdict(int)
    BC = defaultdict(int)
    CA = defaultdict(int)
    ABC = defaultdict(int)
    AB[0], BC[0], CA[0], ABC[(0, 0, 0)] = 1, 1, 1, 1
    ab, bc, ca, abc = 0, 0, 0, 0
    for i in range(N):
        l = cumsumA[i] - cumsumB[i]
        j = cumsumB[i] - cumsumC[i]
        k = cumsumC[i] - cumsumA[i]
        ab += AB.get(l, 0)
        bc += BC.get(j, 0)
        ca += CA.get(k, 0)
        abc += ABC.get((l, j, k), 0)
        AB[l] += 1
        BC[j] += 1
        CA[k] += 1
        ABC[(l, j, k)] += 1

    print((N*(N+1))//2 - ab - bc - ca + 2 * abc)


if __name__ == '__main__':
    main()
