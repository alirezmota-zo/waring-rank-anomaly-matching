"""Exact bounded search: is the binary cubic with tensor data (S30,S21,S12,S03) =
(sum a^3, sum a^2 b, sum a b^2, sum b^3) a sum of exactly N integer cubes (a x + b y)^3, |a|,|b| <= B?"""
import sys
import numpy as np
from mitm import build, ksums, code

def search(target, N, B, show=2):
    f, V = build(B)
    k1 = N // 2; k2 = N - k1
    target = np.array(target, dtype=np.int64)
    S1, I1 = ksums(V, k1)
    S2, I2 = (S1, I1) if k2 == k1 else ksums(V, k2)
    c2 = code(S2); order = np.argsort(c2, kind="stable"); c2s = c2[order]
    need = code(target[None, :] - S1)
    pos = np.searchsorted(c2s, need); pos[pos >= len(c2s)] = len(c2s) - 1
    hit = np.nonzero(c2s[pos] == need)[0]
    out = []
    for h in hit[:show]:
        forms = [tuple(int(t) for t in f[i]) for i in I1[h]] + [tuple(int(t) for t in f[i]) for i in I2[order[pos[h]]]]
        tot = [sum(a**3 for a, b in forms), sum(a*a*b for a, b in forms), sum(a*b*b for a, b in forms), sum(b**3 for a, b in forms)]
        assert tot == list(map(int, target))
        out.append(forms)
    print(f"target={tuple(int(t) for t in target)} N={N} B={B}: hits={len(hit)}", out[:show])
    return len(hit)

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "diag":
        B = int(sys.argv[2])
        for c in [int(t) for t in sys.argv[3].split(",")]:
            search((c, 0, 0, c), 4, B)
    if mode == "odd3":
        # c=2, n=3 on H: 2(x^3+y^3-(x+y)^3) = -6x^2y-6xy^2  -> tensor data (0,-2,-2,0)
        for N in (2, 3, 4, 5):
            search((0, -2, -2, 0), N, 12 if N < 5 else 9)
