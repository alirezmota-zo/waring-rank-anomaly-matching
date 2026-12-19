"""X-charge sum rules: odd integers t_1..t_k with sum t = sum t^3 = D = n(n+1)/2 and at least n positive.
Enumerate all multisets of size k with |t| <= T (meet in the middle on sorted halves)."""
import itertools, sys
from collections import defaultdict

def patterns(D, k, T, need_pos):
    vals = list(range(-T, T + 1, 2)) if T % 2 else list(range(-T + 1, T, 2))
    k1 = k // 2; k2 = k - k1
    def sums(kk):
        d = defaultdict(list)
        for c in itertools.combinations_with_replacement(vals, kk):
            d[(sum(c), sum(x ** 3 for x in c))].append(c)
        return d
    S1 = sums(k1); S2 = S1 if k2 == k1 else sums(k2)
    out = set()
    for (s, c), L1 in S1.items():
        L2 = S2.get((D - s, D - c))
        if L2:
            for a in L1:
                for b in L2:
                    p = tuple(sorted(a + b))
                    if sum(1 for x in p if x > 0) >= need_pos:
                        out.add(p)
    return sorted(out)

if __name__ == "__main__":
    n = int(sys.argv[1]); T = int(sys.argv[2]); ks = [int(x) for x in sys.argv[3].split(",")]
    D = n * (n + 1) // 2
    for k in ks:
        P = patterns(D, k, T, n)
        print(f"n={n} (N={n+4}) D={D}: k={k} odd integers, |t|<={T}, >= {n} positive: {len(P)} patterns", P[:12])
