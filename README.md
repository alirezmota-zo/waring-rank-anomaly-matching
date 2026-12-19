# Arithmetic lower bounds on chiral fermion spectra via the integral Waring rank of U(1)^n 't Hooft anomalies

**Ali Reza Motavalli** · Preprint, 19 December 2026 · [Zenodo record](https://doi.org/10.5281/zenodo.25401620) · CC BY 4.0

[Read the paper](./Waring-Rank-Anomaly-Matching.pdf) · [LaTeX source](./Waring-Rank-Anomaly-Matching.tex) · [Verification scripts](./scripts) · [SHA-256 digests](./SHA256SUMS)

Perturbative cubic 't Hooft anomaly matching for a compact U(1)^n global symmetry in 3+1 dimensions writes the anomaly polynomial as a sum of cubes of integral linear forms, one for each massless Weyl fermion of a free infrared theory. The least number of fermions is therefore the *integral Waring rank* of the anomaly polynomial, an arithmetic refinement of the real rank that would apply if charges were not quantised.

The paper characterises the cubic forms of finite integral rank and proves a 2-adic lower bound, R_Z(A) ≥ 2(n − κ₂(A)) − ρ₂(A), in terms of invariants of the anomaly tensor modulo 2 and 8. For 2(x₁³ + … + xₙ³) the bound gives R_Z = 2n, twice the real rank. The integral rank is not additive: R_Z(3x³ + 3y³) = 5, although R_Z(3x³) = 3.

The application is to the chiral SU(N) gauge theory with an antisymmetric tensor and N − 4 antifundamentals, on the maximal torus of the faithfully acting flavour symmetry. For even N, any infrared phase that preserves this torus and matches its anomaly with free massless fermions contains at least 2N − 9 of them if N ≡ 2 (mod 4) and 2N − 10 if N ≡ 0 (mod 4), whereas N − 3 would suffice for real charges. With the gravitational anomaly as well, the spectrum of Dimopoulos, Raby and Susskind has the least possible number of fermions for N ≤ 8 but not for N ≥ 9: at N = 9 eleven composites suffice instead of fifteen.

## Status

This paper has not been peer reviewed, and its proofs have not been independently verified. As its closing section states, the research programme was conceived by Ali Reza Motavalli, and the arguments were developed, and the paper was written up, with Google's Gemini 4 Neon and Anthropic's Claude. The author takes full responsibility for the content.

## Scripts

The [`scripts`](./scripts) folder holds the programs behind the computer searches and checks quoted in the paper. Its [README](./scripts/README.md) lists which script supports which statement. They need Python 3 with NumPy, and a C compiler.

    cd scripts
    sh run_quick.sh     # about 4 minutes
    sh run_long.sh      # about 15 CPU-minutes

The expected output of both runs is included. The searches are exhaustive only within the stated ranges; they are not proofs of the corresponding unbounded statements.

## Typesetting

Run `pdflatex Waring-Rank-Anomaly-Matching.tex` twice.
