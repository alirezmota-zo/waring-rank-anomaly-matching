"""Exact bounded search: is c*x^3 + c*y^3 a sum of exactly N integer cubes (a x + b y)^3 with |a|,|b| <= B?
Signs are absorbed into the forms.  Meet-in-the-middle on (sum a^3, sum a^2 b, sum a b^2, sum b^3)."""
import sys
import numpy as np

OFF = 1 << 15
BASE = 1 << 16


def code(v):
    v = v.astype(np.int64)
    return ((v[:, 0] + OFF) + BASE * ((v[:, 1] + OFF) + BASE * ((v[:, 2] + OFF) + BASE * (v[:, 3] + OFF))))


def build(B):
    f = np.array([(a, b) for a in range(-B, B + 1) for b in range(-B, B + 1) if (a, b) != (0, 0)], dtype=np.int64)
    a, b = f[:, 0], f[:, 1]
    V = np.stack([a ** 3, a * a * b, a * b * b, b ** 3], axis=1)
    return f, V


def ksums(V, k):
    """all multiset sums of k rows of V, with index arrays"""
    F = len(V)
    if k == 1:
        return V.copy(), np.arange(F)[:, None]
    if k == 2:
        i, j = np.triu_indices(F)
        return V[i] + V[j], np.stack([i, j], axis=1)
    if k == 3:
        outs, idxs = [], []
        for i in range(F):
            j, kk = np.triu_indices(F - i)
            j = j + i
            kk = kk + i
            outs.append(V[i] + V[j] + V[kk])
            idxs.append(np.stack([np.full(len(j), i), j, kk], axis=1).astype(np.int16))
        return np.concatenate(outs), np.concatenate(idxs)
    raise ValueError


def search(c, N, B, show=3):
    f, V = build(B)
    k1 = N // 2
    k2 = N - k1
    target = np.array([c, 0, 0, c], dtype=np.int64)
    S1, I1 = ksums(V, k1)
    S2, I2 = (S1, I1) if k2 == k1 else ksums(V, k2)
    c2 = code(S2)
    order = np.argsort(c2, kind="stable")
    c2s = c2[order]
    need = code(target[None, :] - S1)
    pos = np.searchsorted(c2s, need)
    pos[pos >= len(c2s)] = len(c2s) - 1
    hit = np.nonzero(c2s[pos] == need)[0]
    print(f"c={c} N={N} B={B}: forms={len(f)} halves=({len(S1)},{len(S2)}) hits={len(hit)}")
    for h in hit[:show]:
        left = [tuple(int(t) for t in f[i]) for i in I1[h]]
        right = [tuple(int(t) for t in f[i]) for i in I2[order[pos[h]]]]
        forms = left + right
        tot = [sum(a ** 3 for a, b in forms), sum(a * a * b for a, b in forms),
               sum(a * b * b for a, b in forms), sum(b ** 3 for a, b in forms)]
        print("   ", forms, "check", tot)
    return len(hit)


if __name__ == "__main__":
    c = int(sys.argv[1])
    B = int(sys.argv[3])
    for N in [int(t) for t in sys.argv[2].split(",")]:
        search(c, N, B)
