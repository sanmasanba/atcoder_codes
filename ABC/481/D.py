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
    N, M, S, T = map(int, input().split())
    tmp = [[] for _ in range(N+1)]
    for _ in range(M):
        s, g = map(int, input().split())
        tmp[s].append(g)

    G = [[] for _ in range(N+1)]
    for i in range(N+1):
        f = True
        for j in sorted(tmp[i]):
            if f:
                G[i].append((j, 0))    
                f = False
            else:
                G[i].append((j, 1))

    def dijkstra(G, N, s):
        distances = [INF] * N
        distances[s] = 0
    
        target_nodes = []
        heappush(target_nodes, (0, s))
    
        while target_nodes:
            current_dist, current_node = heappop(target_nodes)
    
            if current_dist > distances[current_node]:
                continue
    
            for next_node, weight in G[current_node]:
                dist = current_dist + weight
                if dist < distances[next_node]:
                    distances[next_node] = dist
                    heappush(target_nodes, (dist, next_node))
    
        return distances

    res = dijkstra(G, N+1, S)
    print(-1 if res[T] == INF else res[T])

if __name__ == '__main__':
    main()
