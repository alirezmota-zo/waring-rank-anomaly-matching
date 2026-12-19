#!/bin/sh
# Everything that finishes in a few minutes.  Requires python3 with numpy, and a C compiler.
set -e
echo "== identities used in Propositions 9, 10, 23 and Remark 11"; python3 identities.py
echo "== Proposition 9: no representation of c(x^3+y^3), c = 3, 4, by four or fewer cubes, |coeff| <= 12"
python3 mitm.py 3 2,3,4 12; python3 mitm.py 4 2,3,4 12
echo "== after Proposition 23: no four-cube representation of c(x^3+y^3), c = 6,14,18,22,30, |coeff| <= 16"
python3 mitm2.py diag 16 6,14,18,22,30
echo "== Proposition 10, Corollary 14, Theorem 17 (N = 7)"; python3 extra_checks.py
echo "== invariants rho_2, kappa_2 on the faithful torus and on H' (Theorems 13 and 21, Remarks 19 and 24)"
python3 tensor_invariants.py; python3 tensor_invariants_more.py
echo "== Theorem 17(b),(c): spectra with fewer fermions than Dimopoulos-Raby-Susskind"; python3 verify_spectrum.py
echo "== Proposition 15 and Lemma 16 checked on all spectra"; python3 check_lemma.py
echo "== Theorem 17(a): exhaustive enumeration of supports and residues"
python3 n8_residue_exhaustive.py; python3 residue_general.py 2 1,2,3; python3 residue_general.py 3 2,4,6; python3 residue_general.py 4 6,8,10
