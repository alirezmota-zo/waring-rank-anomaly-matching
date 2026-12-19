"""Exact verification of a candidate spectrum on the faithful torus of SU(N) with A + (N-4) Fbar.
charges m in Z^n (n = N-4); requirements:
  (lattice)  sum(m) even, and fermionic: sum(m) = 2 (mod 4)   [X-charge t = sum(m)/2 odd]
  (cubic)    sum_a (m_a . alpha)^3 = N p3 + 3 p1 p2             (all coefficients, exactly)
  (gravity)  sum_a m_a = (n+1) (1,...,1)
"""
import itertools
from collections import Counter

def tensor(charges, n):
    T = Counter()
    for m in charges:
        for i in range(n):
            if m[i] == 0: continue
            for j in range(i, n):
                if m[j] == 0: continue
                for k in range(j, n):
                    if m[k]: T[(i, j, k)] += m[i] * m[j] * m[k]
    return T

def target(n):
    N = n + 4
    T = Counter()
    for i in range(n):
        T[(i, i, i)] = N + 3
        for j in range(n):
            if j != i:
                T[tuple(sorted((i, i, j)))] = 1
    return T

def check(charges, n, verbose=True):
    N = n + 4
    okL = all(sum(m) % 4 == 2 for m in charges)
    A = tensor(charges, n); B = target(n)
    keys = set(A) | set(B)
    okC = all(A.get(k, 0) == B.get(k, 0) for k in keys)
    g = [sum(m[i] for m in charges) for i in range(n)]
    okG = all(x == n + 1 for x in g)
    ts = sorted(Counter(sum(m) // 2 for m in charges).items())
    if verbose:
        print(f"N={N} n={n}: fermions={len(charges)}  DRS={n*(n+1)//2}  lattice/parity={okL} cubic={okC} gravity={okG}  X-charges={ts}")
    return okL and okC and okG

def drs(n):
    out = []
    for i in range(n):
        for j in range(i, n):
            m = [0] * n; m[i] += 1; m[j] += 1; out.append(tuple(m))
    return out

def family_n5mod8(n):
    """n = 8k+5:  (k+1) copies of {2 e_i},  one copy of {e_i + 1},  (k+1) singlets -2*1."""
    assert n % 8 == 5
    k = (n - 5) // 8
    out = []
    for _ in range(k + 1):
        for i in range(n):
            m = [0] * n; m[i] = 2; out.append(tuple(m))
    for i in range(n):
        m = [1] * n; m[i] = 2; out.append(tuple(m))
    for _ in range(k + 1):
        out.append(tuple([-2] * n))
    return out

def extend(spec, n):
    """spectrum for n variables -> spectrum for n+1 variables: add {e_c + e_v} (v <= n) and 2 e_c, c = new index."""
    out = [tuple(list(m) + [0]) for m in spec]
    for v in range(n):
        m = [0] * (n + 1); m[v] = 1; m[n] = 1; out.append(tuple(m))
    m = [0] * (n + 1); m[n] = 2; out.append(tuple(m))
    return out

if __name__ == "__main__":
    print("DRS itself:"); [check(drs(n), n) for n in (1, 2, 3, 4, 5, 6)]
    print("new spectra, n = 5 (mod 8):")
    for n in (5, 13, 21, 29):
        s = family_n5mod8(n); assert check(s, n); print("   count formula (n^2+12n+3)/8 =", (n*n + 12*n + 3)//8)
    print("N = 9 spectrum explicitly:", family_n5mod8(5))
    print("extension n -> n+1 starting from n = 5:")
    s = family_n5mod8(5); n = 5
    for _ in range(7):
        s = extend(s, n); n += 1
        assert check(s, n)
