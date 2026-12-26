# Arithmetic Lower Bounds on Chiral Fermion Spectra via the Integral Waring Rank of U(1)^n 't Hooft Anomalies

**Revision of 26 December 2026.** Theorem 12 now cites [Randriambololona, proof of Theorem 2.35 and Corollary 2.36(ii),(iv)](https://arxiv.org/pdf/1312.0022v3#page=25) for the indicator construction and disjoint-support basis. The abstract and discussion specify the charge-lattice model and the physical scenarios considered.

The byline, dedication and contribution statement have been standardized.

**Ali Reza Motavalli** · Independent researcher · Revised unrefereed preprint, 26 December 2026 · [ORCID](https://orcid.org/0009-0002-7640-125X) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

[Read the paper](Waring-Rank-Anomaly-Matching.pdf) · [LaTeX source](Waring-Rank-Anomaly-Matching.tex) · [Source and verification archive](Waring-Rank-Source-and-Checks.zip) · [Original numerical scripts](scripts) · [SHA-256 digests](SHA256SUMS)

The revised paper relates integral Waring rank to perturbative cubic and gravitational torus anomaly matching. It establishes linear growth of the minimum charge-list size, n ≤ M ≤ 12n + 7, for both antisymmetric and symmetric chiral SU(N) charge-lattice models (algebraic n ≥ 5), and a strict real–integral Waring-rank separation for an explicit seven-variable Fano cubic: real rank ≤ 15 < 16 ≤ integral rank ≤ 29. Neither the exact ranks nor a ratio exceeding two is asserted. The torus results do not establish physical existence of a spectrum of nonabelian composites, nor infrared dynamics.

## Verification and scope

The archive includes 27 Lean 4.34.1 modules with pinned Mathlib, strict compilation and native replay receipts, and exact Fano search and anomaly-spectrum checks. The actual Fano polynomial lower bound and the linear charge-count inequalities are verified. The written arguments include the general null-subspace criterion and the physical interpretation of the torus charge-lattice model. The original manuscript and scripts remain byte-for-byte in the archive, and the original scripts remain unchanged in this repository. Original bounded searches are not proofs outside their stated ranges.

Earlier work on triorthogonal codes and integer anomaly-free charge constructions is credited in the manuscript. The results include the parity lifting, explicit Fano rank obstruction and linear upper construction for the specified models. The earlier Zenodo record was voluntarily withdrawn.

The preceding public manuscript is retained at the immutable [prior main commit](https://github.com/alirezmota-zo/waring-rank-anomaly-matching/tree/e7a5cea1e2d460f8f5348910d651547383fe6821).

## Authorship and AI assistance

The author contributed to problem selection, critical interrogation of intermediate arguments, and the direction of solution strategies.

**AI assistance.**  The 19 December 2026 manuscript credits Google Gemini 4 Neon and Anthropic Claude for assistance with the arguments and drafting. The 25 December 2026 revision credits OpenAI ChatGPT and Codex for assistance with mathematical development, formalization, computation and drafting. OpenAI Codex assisted with citation review, editing and typesetting for the 26 December 2026 revision. The manuscript has not undergone independent human peer review.

## Revision record

The [revision record](REVISION-2026-12-26.md) distinguishes these edits from the earlier proof checks.
