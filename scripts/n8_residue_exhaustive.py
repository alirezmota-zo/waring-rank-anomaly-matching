"""Exhaustive check of the residue argument for N = 8 (n = 4).
Each fermion a has an X-charge t_a = 1 + 2u_a + 4v_a (mod 8) and T_a = (t_a^2-1)/8 = u_a + v_a (mod 2).
Supports (indices with odd charge): every pair of {1,2,3,4} an odd number of times, the full set an even number of times.
Necessary conditions:
  V(i): sum_{a: i in supp a} t_a = 3 (mod 8)        W(i): sum_{a: i in supp a} T_a = 0 (mod 2)
  S1:   sum_a t_a = 10 (mod 8)                       S2:   sum_a T_a = 0 (mod 2)
The script enumerates ALL residue assignments for 6 and for 8 fermions."""
import itertools
PAIRS = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
FULL = (0,1,2,3)
def count(sup):
    k = len(sup); sols = 0
    for res in itertools.product(range(4), repeat=k):          # res = u + 2v
        t = [1 + 2*(r & 1) + 4*(r >> 1) for r in res]
        T = [((r & 1) + (r >> 1)) % 2 for r in res]
        if sum(t) % 8 != 2 or sum(T) % 2: continue
        ok = True
        for i in range(4):
            if sum(t[a] for a in range(k) if i in sup[a]) % 8 != 3 or sum(T[a] for a in range(k) if i in sup[a]) % 2:
                ok = False; break
        sols += ok
    return sols
print("6 fermions (one per pair):", count(PAIRS), "residue assignments satisfy all conditions")
print("8 fermions, extras (empty, empty):", count(PAIRS + [(), ()]))
print("8 fermions, extras (full, full):  ", count(PAIRS + [FULL, FULL]))
for p0 in PAIRS:
    print(f"8 fermions, extras on pair {p0}:    ", count(PAIRS + [p0, p0]))
# control: the DRS spectrum (10 fermions: six pairs + four with empty support, all t = 1) must pass
sup = PAIRS + [(), (), (), ()]
t = [1]*10
print("control, DRS residues pass:", sum(t) % 8 == 2 and all(sum(t[a] for a in range(10) if i in sup[a]) % 8 == 3 for i in range(4)))
