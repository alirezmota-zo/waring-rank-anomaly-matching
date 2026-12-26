# Arithmetic Lower Bounds on Chiral Fermion Spectra via the Integral Waring Rank of U(1)^n 't Hooft Anomalies

**Revision of 26 December 2026.** Theorem 12 now cites [Randriambololona, proof of Theorem 2.35 and Corollary 2.36(ii),(iv)](https://arxiv.org/pdf/1312.0022v3#page=25) for the indicator construction and disjoint-support basis. The abstract and discussion specify the charge-lattice model and the physical scenarios considered.

For the antisymmetric theory, the Dimopoulos–Raby–Susskind list has minimum length for 5 ≤ N ≤ 8 among left-handed Weyl charge lists in Dₙ, n = N − 4, with odd X-charge on every row matching both the cubic and mixed gravitational anomalies of the faithful torus. Shorter lists in this class exist for N ≥ 9. These are algebraic charge lists. Their existence does not establish a physical spectrum of composites.

Proposition 27(c) now requires even n ≥ 4. Remark 28(iii) gives an upper bound of 17 for the even-weight Cartan problem at N = 10, by restricting the list in Theorem 19(b)–(c).

**Ali Reza Motavalli** · Independent researcher · Revised unrefereed preprint, 26 December 2026 · [ORCID](https://orcid.org/0009-0002-7640-125X) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

[Read the paper](Waring-Rank-Anomaly-Matching.pdf) · [LaTeX source](Waring-Rank-Anomaly-Matching.tex) · [Source and verification archive](Waring-Rank-Source-and-Checks.zip) · [Original numerical scripts](scripts) · [SHA-256 digests](SHA256SUMS)

The revised paper relates integral Waring rank to perturbative cubic and gravitational torus anomaly matching. It establishes linear growth of the minimum charge-list size with odd X-charge on every row and both anomalies matched, n ≤ M ≤ 12n + 7, for both antisymmetric and symmetric chiral SU(N) charge-lattice models (algebraic n ≥ 5), and a strict real–integral Waring-rank separation for an explicit seven-variable Fano cubic: real rank ≤ 15 < 16 ≤ integral rank ≤ 29. Neither the exact ranks nor a ratio exceeding two is asserted. The torus results do not establish physical existence of a spectrum of nonabelian composites, nor infrared dynamics.

## Verification and scope

The archive retains the earlier 27 Lean 4.34.1 modules with pinned Mathlib, strict compilation and native replay receipts, and exact Fano search and anomaly-spectrum checks. The actual Fano polynomial lower bound and the linear charge-count inequalities are verified. The written arguments include the general null-subspace criterion and the physical interpretation of the torus charge-lattice model. The original manuscript and scripts remain byte-for-byte in the archive, and the original scripts remain unchanged in this repository. Original bounded searches are not proofs outside their stated ranges.

The separate boundary/WaringBoundary.lean module checks the n = 2 cancellation, the pairing construction, the range conditions, the four even weights at N = 8 and the 17-row identities at N = 10. The two-sided estimate takes the lower bound of Theorem 25 as a hypothesis. The lattice interpretation and the physical implications remain written arguments. See boundary/README.md and boundary/verify.log in the archive for the precise scope and the two kernel replays.

Earlier work on triorthogonal codes and integer anomaly-free charge constructions is credited in the manuscript. The results include the parity lifting, explicit Fano rank obstruction and linear upper construction for the specified models. The earlier Zenodo record was voluntarily withdrawn.

The [19 December manuscript](https://github.com/alirezmota-zo/waring-rank-anomaly-matching/tree/e7a5cea1e2d460f8f5348910d651547383fe6821) and [preceding 26 December revision](https://github.com/alirezmota-zo/waring-rank-anomaly-matching/tree/1c0f623e38e91f642c226b86559772e0e5726d38) remain archived.

## Authorship and AI assistance

The author contributed to problem selection, critical interrogation of intermediate arguments, and the direction of solution strategies.

**AI assistance.**  The 19 December 2026 manuscript credits Google Gemini 4 Neon and Anthropic Claude for assistance with the arguments and drafting. The 25 December 2026 revision credits OpenAI ChatGPT and Codex for assistance with mathematical development, formalization, computation and drafting. The 25 December README also credits Google Gemini with mathematical critique and refinement. OpenAI Codex assisted with citation review, mathematical checks, Lean proofs of the boundary cases, editing and typesetting for the 26 December 2026 revision. The manuscript has not undergone independent human peer review.

## Revision record

The [revision record](REVISION-2026-12-26.md) distinguishes these edits from the earlier proof checks.

---

[Voluntary gifts](https://alirezmota-zo.github.io/donate)
