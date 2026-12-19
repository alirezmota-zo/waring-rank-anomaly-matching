"""Odd n: permutation-symmetric spectra built from 'vector' families {a e_i + b (1..1)}_i (n fermions each)
and singlets c (1..1).  Conditions (derived by expanding the cubes):
  sum a^3 = n+4,  sum a^2 b = 1,  sum (3 a b^2 + n b^3) + sum c^3 = 0,
  gravity: sum (a + n b) + sum c = n+1,   fermion parity: a + n b = 2 (mod 4),  n c = 2 (mod 4)."""
import itertools, sys
from verify_spectrum import check

def search(n, Kmax, Lmax, A, Bb, C):
    best = None
    fam = [(a, b) for a in range(-A, A + 1) for b in range(-Bb, Bb + 1) if a != 0 and (a + n * b) % 4 == 2]
    sing = [c for c in range(-C, C + 1) if (n * c) % 4 == 2]
    # precompute singlet multisets: (sum c, sum c^3) -> tuple
    sdict = {}
    for L in range(0, Lmax + 1):
        for cs in itertools.combinations_with_replacement(sing, L):
            key = (sum(cs), sum(c ** 3 for c in cs))
            if key not in sdict: sdict[key] = cs
    for K in range(1, Kmax + 1):
        for fs in itertools.combinations_with_replacement(fam, K):
            if sum(a ** 3 for a, b in fs) != n + 4: continue
            if sum(a * a * b for a, b in fs) != 1: continue
            W = sum(3 * a * b * b + n * b ** 3 for a, b in fs)
            G = n + 1 - sum(a + n * b for a, b in fs)
            cs = sdict.get((G, -W))
            if cs is None: continue
            cnt = n * K + len(cs)
            if best is None or cnt < best[0]:
                best = (cnt, fs, cs)
    return best

def build(n, fs, cs):
    out = []
    for a, b in fs:
        for i in range(n):
            m = [b] * n; m[i] += a; out.append(tuple(m))
    for c in cs:
        out.append(tuple([c] * n))
    return out

if __name__ == "__main__":
    for n in range(3, 24, 2):
        r = search(n, 4, 3, 4, 3, 14)
        if r is None:
            print(f"n={n} (N={n+4}): nothing found in range; DRS = {n*(n+1)//2}")
            continue
        cnt, fs, cs = r
        ok = check(build(n, fs, cs), n, verbose=False)
        print(f"n={n} (N={n+4}): {cnt} fermions (DRS {n*(n+1)//2}); families (a,b) = {fs}, singlets = {cs}; verified = {ok}")
