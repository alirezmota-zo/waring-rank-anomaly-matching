"""Mod-9 check for Proposition 10, and the invariants rho_2 and kappa_2 of the anomaly on the faithful torus and on H'."""
import itertools, random, sys
from fractions import Fraction as Fr
random.seed(11)

# ---------------- Proposition 10: 2x^3 - 6xy^2
def prop6_types():
    types = set()
    for p in range(3):
        for q in range(3):
            c = lambda t: (0, 1, -1)[t % 3]
            for chi in (1, -1):
                types.add((chi * c(p), chi * c(p + q), chi * c(p - q)))
    return sorted(types)

def prop6_mod9(maxN):
    T = prop6_types()
    res = {}
    for N in range(0, maxN + 1):
        ok = False
        for combo in itertools.combinations_with_replacement(T, N):
            s = tuple(sum(c[i] for c in combo) % 9 for i in range(3))
            if s == (2 % 9, -4 % 9, -4 % 9):
                ok = True; break
        res[N] = ok
    return T, res

# ---------------- the cubic F_{N,n} = N p3 + 3 p1 p2 on D_n^*
def T_form(N):
    def T(x, y, z):
        return (N * sum(a * b * c for a, b, c in zip(x, y, z))
                + sum(x) * sum(b * c for b, c in zip(y, z))
                + sum(y) * sum(a * c for a, c in zip(x, z))
                + sum(z) * sum(a * b for a, b in zip(x, y)))
    return T

def basis_full(n):
    B = [[Fr(int(k == i)) for k in range(n)] for i in range(n - 1)]
    B.append([Fr(1, 2)] * n)
    return B

def basis_Hprime(n):
    # zero-sum sublattice of D_n^*: e_i - e_n (i <= n-2) and h = 1/2(1,..,1,-1,..,-1) (n even)
    B = []
    for i in range(n - 2):
        v = [Fr(0)] * n; v[i] = Fr(1); v[n - 1] = Fr(-1); B.append(v)
    B.append([Fr(1, 2)] * (n // 2) + [Fr(-1, 2)] * (n // 2))
    return B

def rank_f2(rows):
    rows = [r[:] for r in rows]; rk = 0
    nc = len(rows[0]) if rows else 0
    for col in range(nc):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col]), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][col]:
                rows[i] = [a ^ b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def comb(B, c):
    n = len(B[0])
    return [sum(ci * b[k] for ci, b in zip(c, B)) for k in range(n)]

def analyse(N, n, B, label, verbose=True):
    """returns (integral, rho2, null classes under refined criterion, null classes under mod-8-only criterion)"""
    T = T_form(N); d = len(B)
    tau = {}
    integral = True
    for a, b, c in itertools.combinations_with_replacement(range(d), 3):
        v = T(B[a], B[b], B[c])
        if v.denominator != 1: integral = False
        tau[(a, b, c)] = v
    t3 = lambda a, b, c: tau[tuple(sorted((a, b, c)))]
    G = [[int(t3(i, i, j)) % 2 for j in range(d)] for i in range(d)]
    sym = all(G[i][j] == G[j][i] for i in range(d) for j in range(d))
    rho = rank_f2(G)
    refined, old = [], []
    for v in itertools.product((0, 1), repeat=d):
        if not any(v): continue
        w = comb(B, v)
        c1 = all(int(T(w, B[j], B[k])) % 2 == 0 for j in range(d) for k in range(j, d))
        c2 = all(int(T(w, w, B[j])) % 4 == 0 for j in range(d))
        c3 = int(T(w, w, w)) % 8 == 0
        if c1 and c2 and c3: refined.append(v)
        # mod-8-only: all lifts have A = 0 mod 8  (sample lifts w + 2u, u in {-1,0,1}^d subset)
        allz = True
        for _ in range(60):
            u = [random.randint(-2, 2) for _ in range(d)]
            ww = comb(B, [vi + 2 * ui for vi, ui in zip(v, u)])
            if int(T(ww, ww, ww)) % 8: allz = False; break
        if allz: old.append(v)
    if verbose:
        print(f"{label}: N={N} n={n} dim={d} integral={integral} G-sym={sym} rho2={rho} "
              f"#refined-null={len(refined)} #mod8-null={len(old)}  => bound 2*dim - rho2 - 2*kappa "
              f"(kappa=0 if no refined-null): {2*d - rho if not refined else 'kappa>0'}")
    return integral, rho, refined, old, tau

def uv_check(N, model):
    """exact check that UV fields give N p3 + 3 p1 p2 and the candidate multiplet matches; random points."""
    n = N - 4 if model == "A" else N + 4
    dimR = N * (N - 1) // 2 if model == "A" else N * (N + 1) // 2
    T = T_form(N)
    ok = True
    for _ in range(40):
        al = [Fr(random.randint(-9, 9), random.choice((1, 2))) for _ in range(n)]
        S = sum(al)
        uv3 = dimR * (Fr(-2, N) * S) ** 3 + N * sum((a + S / N) ** 3 for a in al)
        uvg = dimR * (Fr(-2, N) * S) + N * sum((a + S / N) for a in al)
        F = T(al, al, al)
        if model == "A":
            ir3 = sum((al[i] + al[j]) ** 3 for i in range(n) for j in range(i, n))
            irg = sum((al[i] + al[j]) for i in range(n) for j in range(i, n)); g = (n + 1) * S
        else:
            ir3 = sum((al[i] + al[j]) ** 3 for i in range(n) for j in range(i + 1, n))
            irg = sum((al[i] + al[j]) for i in range(n) for j in range(i + 1, n)); g = (n - 1) * S
        ok &= (uv3 == F == ir3) and (uvg == g == irg)
        # quadratic identity: D F / 6 = (N-2) p2 + p1^2
    return ok

if __name__ == "__main__":
    T, res = prop6_mod9(6)
    print("Proposition 10 (form 2x^3 - 6xy^2): mod-9 types:", T)
    print("Proposition 10: residue vector (2,-4,-4) reachable with N terms:", res)
    for N in (6, 8, 10, 12, 14, 16, 18):
        print(f"UV = N p3 + 3 p1 p2 = candidate multiplet, with gravity:  A-model N={N}: {uv_check(N, 'A')}   S-model N={N}: {uv_check(N, 'S')}")
    print("--- full faithful torus, A-model (n = N-4)")
    for N in (6, 8, 10, 12, 14, 16, 18):
        n = N - 4
        r = analyse(N, n, basis_full(n), "A full")
        if N in (6, 10):
            print("     refined-null:", r[2], " mod8-null:", r[3])
    print("--- full faithful torus, S-model (n = N+4)")
    for N in (2, 4, 6, 8, 10):
        n = N + 4
        analyse(N, n, basis_full(n), "S full")
    print("--- SU(n) Cartan with physical weights (lattice H'), A-model")
    for N in (6, 8, 10, 12, 14, 16, 18):
        n = N - 4
        if n >= 2:
            r = analyse(N, n, basis_Hprime(n), "A H'")
            if N in (8, 10): print("     refined-null:", r[2], " mod8-null:", r[3])
    # N = 6 value at c = (1,1)
    B = basis_full(2); w = comb(B, (1, 1)); T6 = T_form(6)
    print("N=6: A_UV(c=(1,1)) =", T6(w, w, w))
    # N = 10: the class (1,1,1,0,0,1)
    B = basis_full(6); T10 = T_form(10); v = (1, 1, 1, 0, 0, 1)
    resid = set()
    for _ in range(4000):
        u = [random.randint(-3, 3) for _ in range(6)]
        ww = comb(B, [vi + 2 * ui for vi, ui in zip(v, u)])
        resid.add(int(T10(ww, ww, ww)) % 8)
    w = comb(B, v)
    odd = [(j, k) for j in range(6) for k in range(j, 6) if int(T10(w, B[j], B[k])) % 2]
    print("N=10 class (1,1,1,0,0,1): residues of A over 4000 lifts mod 8:", sorted(resid), "; pairs (j,k) with T(w,u_j,u_k) odd:", odd[:6])
