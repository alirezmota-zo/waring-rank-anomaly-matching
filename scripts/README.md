# Verification scripts

Companion code for *Arithmetic Lower Bounds on Chiral Fermion Spectra via the Integral Waring Rank of U(1)^n 't Hooft Anomalies* (A. R. Motavalli).

Requirements: Python 3 with NumPy, and a C compiler for `percoord.c`. No network access is needed.

    sh run_quick.sh     # about 4 minutes; output in expected_quick_output.txt
    sh run_long.sh      # about 15 CPU-minutes; output in expected_long_output.txt

## What each statement in the paper relies on

| Statement in the paper | Script | What it does |
|---|---|---|
| Identities (12)-(14), (17); the twelve weights at N = 10; congruences of Remark 11(b) | `identities.py` | exact polynomial expansion |
| After Proposition 10: no representation of 3(x^3+y^3), 4(x^3+y^3) by four or fewer cubes, coefficients up to 12 | `mitm.py 3 2,3,4 12`, `mitm.py 4 2,3,4 12` | exact meet-in-the-middle search |
| After Proposition 10: 2x^3 - 6xy^2 has no representation by five or fewer cubes, coefficients up to 9 | `extra_checks.py` (part 1) | same |
| After Proposition 23: no four-cube representation of c(x^3+y^3), c = 6, 14, 18, 22, 30, coefficients up to 16 | `mitm2.py diag 16 6,14,18,22,30` | same |
| After Corollary 14: at N = 6 the three composites are the only three-fermion spectrum with charges up to 12 | `extra_checks.py` (part 2) | exhaustive search |
| Theorem 13, Theorem 21, Remarks 19 and 24: the invariants rho_2 and kappa_2 | `tensor_invariants.py`, `tensor_invariants_more.py` | direct computation from the anomaly tensor, N up to 18 |
| Theorem 17(b),(c): spectra with fewer fermions than Dimopoulos-Raby-Susskind for N >= 9 | `verify_spectrum.py` | exact check of the cubic anomaly, the gravitational anomaly and fermion parity |
| Proposition 15 and Lemma 16 | `check_lemma.py` | checks the sum rules and the parity/residue conditions on every spectrum constructed |
| Theorem 17(a): minimality for N = 6, 7, 8 | `n8_residue_exhaustive.py`, `residue_general.py` | exhaustive enumeration of supports and of X-charge residues modulo 8 (independent of the proof in the text) |
| Theorem 17(a), N = 7: no admissible X-charge pattern with four fermions | `extra_checks.py` (part 3) | search with X-charges up to 201 |
| Remark 18(b): at N = 9 no spectrum with 7 fermions (charges up to 20) or 9 fermions (charges up to 8) | `genpat.py`, `percoord.c` (see `run_long.sh`) | X-charge patterns from the sum rules, then exhaustive bounded search |

`odd_ansatz.py` searches permutation-symmetric spectra for odd N (it finds the families of Theorem 17(b)); `xpatterns.py` enumerates the X-charge patterns allowed by the sum rules of Proposition 15.

The searches are exhaustive only within the stated ranges. They support the statements quoted above; they are not proofs of the corresponding unbounded statements.
