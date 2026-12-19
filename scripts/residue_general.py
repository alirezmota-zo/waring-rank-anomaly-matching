"""Residue test for general n (N = n+4).  A fermion has support S (indices with odd charge, |S| even) and X-charge
t = 1+2u+4v (mod 8), T = (t^2-1)/8 = u+v (mod 2).  Necessary conditions for matching both anomalies:
  mod-2 tensor:  #{a: i in S_a} = N+3,  #{a: i,j in S_a} = 1,  #{a: i,j,k in S_a} = 0   (mod 2)
  V(i): sum_{a: i in S_a} t_a = n-1 (mod 8)      W(i): sum_{a: i in S_a} T_a = 0 (mod 2)
  S1: sum t_a = n(n+1)/2 (mod 8)                  S2: sum T_a = 0 (mod 2)
For a given number k of fermions, enumerate all support multisets and all residues; report whether any passes."""
import itertools, sys
from collections import Counter

def support_multisets(n, k):
    subsets = [frozenset(c) for r in range(0, n + 1, 2) for c in itertools.combinations(range(n), r)]
    nonempty = [s for s in subsets if s]
    N = n + 4
    # required parities
    def ok(ms):
        for i in range(n):
            if sum(1 for s in ms if i in s) % 2 != (N + 3) % 2: return False
        for i, j in itertools.combinations(range(n), 2):
            if sum(1 for s in ms if i in s and j in s) % 2 != 1: return False
        for i, j, l in itertools.combinations(range(n), 3):
            if sum(1 for s in ms if i in s and j in s and l in s) % 2 != 0: return False
        return True
    out = []
    # choose multiset of nonempty supports of size <= k (rest empty)
    for r in range(0, k + 1):
        for ms in itertools.combinations_with_replacement(range(len(nonempty)), r):
            sup = [nonempty[x] for x in ms]
            if ok(sup):
                out.append(sup + [frozenset()] * (k - r))
    return out

def residues_pass(n, sup):
    k = len(sup)
    D = n * (n + 1) // 2
    groups = Counter(sup)                      # identical supports are interchangeable: use sorted residues per group
    keys = list(groups)
    def rec(gi, tsum, Tsum, vt, vT):
        if gi == len(keys):
            if tsum % 8 != D % 8 or Tsum % 2: return False
            return all(vt[i] % 8 == (n - 1) % 8 and vT[i] % 2 == 0 for i in range(n))
        S = keys[gi]; mult = groups[S]
        for res in itertools.combinations_with_replacement(range(4), mult):
            ts = sum(1 + 2 * (r & 1) + 4 * (r >> 1) for r in res); Ts = sum((r & 1) + (r >> 1) for r in res)
            vt2 = list(vt); vT2 = list(vT)
            for i in S: vt2[i] += ts; vT2[i] += Ts
            if rec(gi + 1, tsum + ts, Tsum + Ts, vt2, vT2): return True
        return False
    return rec(0, 0, 0, [0] * n, [0] * n)

if __name__ == "__main__":
    n = int(sys.argv[1])
    for k in [int(x) for x in sys.argv[2].split(",")]:
        ms = support_multisets(n, k)
        passing = [s for s in ms if residues_pass(n, s)]
        print(f"n={n} (N={n+4}), {k} fermions: {len(ms)} support configurations satisfy the mod-2 tensor; {len(passing)} also admit residues", flush=True)
        for s in passing[:3]:
            print("     e.g. supports:", [tuple(sorted(x)) for x in s])
