import itertools, random
from fractions import Fraction as Fr
from tensor_invariants import analyse, basis_Hprime, basis_full, T_form, comb
random.seed(5)
print("--- root-lattice cubic c*sum x_i^3 on H' (even n), general c = 2 mod 4")
for c in (2, 6, 10, 14):
    for n in (4, 6, 8, 10):
        analyse(c, n, basis_Hprime(n), f"c={c} H'")
print("--- same on H (basis e_i - e_n): expect kappa = 1 for even n (class of all-ones), 0 for odd n")
def basis_H(n):
    B = []
    for i in range(n - 1):
        v = [Fr(0)] * n; v[i] = Fr(1); v[n - 1] = Fr(-1); B.append(v)
    return B
for c in (2, 10):
    for n in (3, 4, 5, 6, 7, 8):
        r = analyse(c, n, basis_H(n), f"c={c} H ", verbose=False)
        print(f"c={c} n={n} on H: rho2={r[1]} refined-null={r[2]} mod8-null={r[3]}")
print("--- sum rules and the quadratic identity on the DRS spectrum, and at random points")
for N in (5, 6, 7, 8, 10, 12):
    n = N - 4
    ms = []
    for i in range(n):
        for j in range(i, n):
            m = [0] * n; m[i] += 1; m[j] += 1; ms.append(m)
    ok = True
    for _ in range(20):
        al = [Fr(random.randint(-7, 7), random.choice((1, 2, 3))) for _ in range(n)]
        lhs = sum(Fr(sum(m), 2) * sum(a * b for a, b in zip(m, al)) ** 2 for m in ms)
        rhs = (N - 2) * sum(a * a for a in al) + sum(al) ** 2
        ok &= lhs == rhs
    b = [Fr(1, 2)] * n
    T = T_form(N)
    print(f"N={N}: quadratic identity {ok};  A(b) = {T(b,b,b)}  g.b = {(n+1)*Fr(n,2)}  n(n+1)/2 = {n*(n+1)//2}")
# general tau values
for N in (6, 8, 10, 12):
    for model, n in (("A", N - 4), ("S", N + 4)):
        B = basis_full(n); T = T_form(N)
        vals = dict(iii=T(B[0], B[0], B[0]), iij=T(B[0], B[0], B[1]) if n > 2 else None,
                    ijk=T(B[0], B[1], B[2]) if n > 3 else None, ijn=T(B[0], B[1], B[n-1]) if n > 2 else None,
                    iin=T(B[0], B[0], B[n-1]), inn=T(B[0], B[n-1], B[n-1]), nnn=T(B[n-1], B[n-1], B[n-1]))
        print(model, "N=", N, "n=", n, {k: (int(v) if v is not None else None) for k, v in vals.items()})
