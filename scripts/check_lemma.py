"""Numerical check of the sum rules and of the parity/residue lemma on all spectra constructed so far."""
import itertools
from verify_spectrum import check, drs, family_n5mod8, extend
from odd_ansatz import build

def lemma_ok(spec, n):
    N = n + 4
    t = [sum(m) // 2 for m in spec]
    assert all(sum(m) % 2 == 0 and x % 2 for m, x in zip(spec, t))
    D = n * (n + 1) // 2
    ok = sum(t) == D and sum(x ** 3 for x in t) == D
    ok &= all(sum(x * x * m[i] for x, m in zip(t, spec)) == n + 1 for i in range(n))            # sum t^2 m = (n+1) 1
    for i in range(n):
        for j in range(n):
            ok &= sum(x * m[i] * m[j] for x, m in zip(t, spec)) == (N - 2) * (i == j) + 1       # sum t m m^T = (N-2) I + J
    S = [frozenset(i for i in range(n) if m[i] % 2) for m in spec]
    A = [set(a for a in range(len(spec)) if i in S[a]) for i in range(n)]
    ok &= all(len(s) % 2 == 0 for s in S)
    ok &= all(len(A[i]) % 2 == (N + 1) % 2 for i in range(n))
    ok &= all(len(A[i] & A[j]) % 2 == 1 for i, j in itertools.combinations(range(n), 2))
    ok &= all(len(A[i] & A[j] & A[k]) % 2 == 0 for i, j, k in itertools.combinations(range(n), 3))
    u = lambda X: sum(1 for a in X if t[a] % 4 == 3)
    ok &= all((len(A[i]) + 6 * u(A[i])) % 8 == (n - 1) % 8 for i in range(n))
    ok &= (len(spec) + 6 * u(range(len(spec)))) % 8 == D % 8
    return ok

specs = []
for n in range(1, 9): specs.append((n, drs(n), "DRS"))
for n in (5, 13, 21): specs.append((n, family_n5mod8(n), "family n=5 mod 8"))
s = family_n5mod8(5); n = 5
for _ in range(6):
    s = extend(s, n); n += 1; specs.append((n, s, "extended"))
specs.append((11, build(11, ((-1, 1), (2, 0), (2, 0)), (-2,)), "family n=3 mod 8"))
specs.append((19, build(19, ((-1, 1), (2, 0), (2, 0), (2, 0)), (-2, -2)), "family n=3 mod 8"))
specs.append((7, build(7, ((1, -1), (1, -1), (1, 3), (2, 0)), (-6, 2)), "ansatz n=7"))
allok = True
for n, sp, name in specs:
    v = check(sp, n, verbose=False); l = lemma_ok(sp, n)
    allok &= v and l
    print(f"n={n:2d} N={n+4:2d} {name:18s} fermions={len(sp):3d} DRS={n*(n+1)//2:3d}  valid spectrum={v}  sum rules + lemma={l}")
print("ALL OK:", allok)
