"""Small exact searches quoted in the paper.
 (1) B(x,y) = 2x^3 - 6xy^2 is not a sum of five or fewer cubes of integral linear forms with |coefficients| <= 12 (N<=4) / 9 (N=5).
 (2) N = 6 on the faithful torus: no spectrum with one or two fermions (|charges| <= 60), and the
     Dimopoulos-Raby-Susskind spectrum is the only three-fermion spectrum with |charges| <= 12.
 (3) N = 7: no four odd integers with sum t = sum t^3 = 6 and at least three positive (|t| <= 201)."""
from mitm2 import search
from xpatterns import patterns

print("(1) binary form 2x^3 - 6xy^2, tensor data (2,0,-2,0):")
for N, B in ((2, 12), (3, 12), (4, 12), (5, 9), (6, 6)):
    search((2, 0, -2, 0), N, B, show=1)

print("(2) N = 6: A_UV = 9x^3 + 3x^2y + 3xy^2 + 9y^3, tensor data (9,1,1,9):")
tgt = (9, 1, 1, 9)
vec = lambda a, b: (a**3, a*a*b, a*b*b, b**3)
B = 60
forms = [(a, b) for a in range(-B, B + 1) for b in range(-B, B + 1) if (a, b) != (0, 0)]
d = {}
for f in forms: d.setdefault(vec(*f), []).append(f)
one = [f for f in forms if vec(*f) == tgt]
two = [(f, d[tuple(t - x for t, x in zip(tgt, vec(*f)))][0]) for f in forms if tuple(t - x for t, x in zip(tgt, vec(*f))) in d]
print("   one-fermion solutions:", one, "  two-fermion solutions with |charge| <= 60:", two)
Bs = 12
fs = [(a, b) for a in range(-Bs, Bs + 1) for b in range(-Bs, Bs + 1) if (a, b) != (0, 0)]
dd = {}
for f in fs: dd.setdefault(vec(*f), []).append(f)
sols = set()
for i, f in enumerate(fs):
    for g in fs[i:]:
        need = tuple(t - x - y for t, x, y in zip(tgt, vec(*f), vec(*g)))
        for h in dd.get(need, []):
            sols.add(tuple(sorted((f, g, h))))
print("   three-fermion solutions with |charge| <= 12:", sorted(sols))

print("(3) N = 7: X-charge patterns with four fermions, |t| <= 201:", patterns(6, 4, 201, 3))
