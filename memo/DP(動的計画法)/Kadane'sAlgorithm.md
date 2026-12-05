# Kadane's algorithm

## 概要

数列のうち、連続する部分列の総和が最大のものを求める。

## 方法

DPを使って、`O(N)`で計算できる。
長さ$N$の数列$A$に対して、以下のDPを考える。

$$
\mathrm{DP}[i] =
\begin{cases}
\mathrm{DP}[i-1] + A[i] \dots (1)\\
A[i] \dots (2)
\end{cases}
$$

$(1)$は、「ある部分列に$A[i]$を加えた場合」、$(2)$は、「新たに$A[i]$から部分列を始める場合」といえる。つまりDPは、**$A[i]$で終わる部分数列で最大となる総和**を保持しているといえる。

## コード

```Python
def main():
    # intput
    N = int(input())
    A = list(map(int, input().split()))
    dp = [0] * (N+1)
    for i, a in enumerate(A):
        dp[i+1] = max(a, dp[i]+a)           
    print(max(dp))
```