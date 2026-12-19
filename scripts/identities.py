import itertools, random
from collections import defaultdict
from math import comb
random.seed(1)

# ---- tiny exact polynomial arithmetic (dict: exponent tuple -> int)
def lin(coeffs):
    n = len(coeffs); p = {}
    for i, c in enumerate(coeffs):
        if c:
            e = [0]*n; e[i] = 1; p[tuple(e)] = c
    return p
def mul(p, q):
    r = defaultdict(int)
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            r[tuple(a+b for a, b in zip(e1, e2))] += c1*c2
    return {e: c for e, c in r.items() if c}
def add(p, q, s=1):
    r = defaultdict(int, p)
    for e, c in q.items(): r[e] += s*c
    return {e: c for e, c in r.items() if c}
def cube(coeffs):
    l = lin(coeffs); return mul(mul(l, l), l)
def sumcubes(forms, n):
    tot = {}
    for sgn, f in forms:
        tot = add(tot, cube(f), sgn)
    return tot
def diag(c, n):
    p = {}
    for i in range(n):
        e = [0]*n; e[i] = 3; p[tuple(e)] = c
    return p

# ---- binary identities
I1 = [(2,(1,1)), (1,(1,2)), (1,(2,1)), (-1,(2,2))]
I2 = [(1,(1,0)), (1,(1,1)), (1,(7,-5)), (-1,(6,-4)), (-1,(5,-4))]
I3 = [(1,(4,5)), (1,(7,6)), (1,(11,10)), (-1,(12,11))]
def expand(I):
    tot = {}
    for m, f in I:
        tot = add(tot, cube(f), m)
    return tot
print("I1 (3x^3+3y^3, 5 cubes):", expand(I1) == diag(3, 2), "count", sum(abs(m) for m, _ in I1))
print("I2 (4x^3+4y^3, 5 cubes):", expand(I2) == diag(4, 2), "count", sum(abs(m) for m, _ in I2))
print("I3 (10x^3+10y^3, 4 cubes):", expand(I3) == diag(10, 2), "count", sum(abs(m) for m, _ in I3))

# ---- cube-lattice generators (Lemma)
x, y, z = (1,0,0), (0,1,0), (0,0,1)
g1 = sumcubes([(1,(1,1,0)), (-1,x), (-1,y)], 3)            # 3x^2y+3xy^2
g2 = sumcubes([(1,(1,1,0)), (-1,(1,-1,0)), (-2,y)], 3)     # 6x^2y
g3 = sumcubes([(1,(1,1,1)), (-1,(1,1,0)), (-1,(1,0,1)), (-1,(0,1,1)), (1,x), (1,y), (1,z)], 3)  # 6xyz
print("generators:", g1 == {(2,1,0):3, (1,2,0):3}, g2 == {(2,1,0):6}, g3 == {(1,1,1):6})

# ---- mod 9 identities (coefficientwise)
for n in (2, 3, 5):
    lhs = diag(4, n); rhs = add(diag(1, n), {e: 3*c for e, c in cube((1,)*n).items()})
    d = add(lhs, rhs, -1)
    print(f"n={n}: 4 sum x^3 == sum x^3 + 3 (sum x)^3 mod 9:", all(c % 9 == 0 for c in d.values()),
          "| 3 sum x^3 == 3 (sum x)^3 mod 9:", all(c % 9 == 0 for c in add(diag(3, n), {e: 3*c for e, c in cube((1,)*n).items()}, -1).values()))

# ---- N=10, n=6: twelve-cube decomposition on Z^6 (hence on H); parity and gravitational sum
forms = []
for (i, j) in [(0,1), (2,3), (4,5)]:
    for m, (a, b) in I3:
        f = [0]*6; f[i] = a; f[j] = b; forms.append((m, tuple(f)))
print("N=10: 12 cubes give 10*sum x_i^3 on Z^6:", sumcubes(forms, 6) == diag(10, 6), "count", sum(abs(m) for m, _ in forms))
print("   coordinate sums of the weights (sign absorbed):", sorted(m*sum(f) for m, f in forms))
print("   gravitational sum:", [sum(m*f[i] for m, f in forms) for i in range(6)])
# ---- N=8, n=4
print("N=8: (2x_i)^3:", sumcubes([(1, tuple(2 if k == i else 0 for k in range(4))) for i in range(4)], 4) == diag(8, 4))

# ---- faithful lattice H' for n=10, N=14 (n = N-4, both = 2 mod 4): sample lifts
def sample_half(n, R=9):
    while True:
        a = [random.choice(range(-R, R+1, 2)) for _ in range(n-1)]
        last = -sum(a)
        if last % 2 and abs(last) <= 3*R: return a + [last]
for (n, N) in [(6, 10), (10, 14), (14, 18)]:
    res = defaultdict(set)
    for _ in range(60000):
        a = sample_half(n)
        val = N*sum(t**3 for t in a)
        assert val % 8 == 0
        p = sum(1 for t in a if t % 4 == 1)
        res[min(p, n-p)].add((val//8) % 8)
    print(f"H' half-integral lifts n={n}, N={N}: residues of A(w) mod 8 by min(p,n-p):", {k: sorted(v) for k, v in sorted(res.items())})
    # evenness of T(u,u,v) on H' (u,v half-integral or integral)
    ok = True
    for _ in range(4000):
        def vec():
            if random.random() < 0.5:
                return [t/2 for t in sample_half(n)]
            w = [random.randint(-4, 4) for _ in range(n-1)]; return w + [-sum(w)]
        u, v = vec(), vec()
        t = N*sum(a*a*b for a, b in zip(u, v))
        if abs(t - round(t)) > 1e-9 or round(t) % 2: ok = False
        s = N*sum(a**3 for a in u)
        if abs(s - round(s)) > 1e-9 or round(s) % 2: ok = False
    print("   A and T(u,u,v) even on H':", ok)
