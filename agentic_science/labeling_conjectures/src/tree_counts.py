#!/usr/bin/env python3
"""Number of unlabeled trees t(n) (OEIS A000055) via Otter's formula, exact integers."""
import sys


def tree_counts(N):
    r = [0] * (N + 2)  # rooted trees, A000081
    r[1] = 1
    for n in range(1, N):
        s = 0
        for k in range(1, n + 1):
            s += sum(d * r[d] for d in range(1, k + 1) if k % d == 0) * r[n - k + 1]
        r[n + 1] = s // n
    t = {}
    for n in range(1, N + 1):
        s = sum(r[i] * r[n - i] for i in range(1, n))
        if n % 2 == 0:
            s -= r[n // 2]
        t[n] = r[n] - s // 2
    return t


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    for n, v in tree_counts(N).items():
        print(n, v)
