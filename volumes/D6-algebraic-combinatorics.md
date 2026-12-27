# D6 Algebraic Combinatorics

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D6

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [D2 Combinatorics](../volumes/D2-combinatorics.md), [A8 Representations of Finite Groups](../volumes/A8-representations-of-finite-groups.md).

## Why read it

Young tableaux, symmetric functions and the representations of the symmetric and general linear groups are one subject seen from three sides. This volume teaches the combinatorial side well enough that you can compute characters, tensor products and induced representations by moving boxes in tableaux.

**Milestone.** The Littlewood-Richardson rule, proved by jeu de taquin: the coefficient of s_nu in s_lambda s_mu counts Littlewood-Richardson tableaux, and it is the multiplicity in tensor products of representations of GL_n and in induced representations of symmetric groups.

## Chapters in the plan

1 Partitions, tableaux and the hook length formula; 2 Symmetric polynomials and the ring of symmetric functions; 3 The classical bases and the Hall inner product; 4 Schur functions: tableaux and alternants; 5 Quasisymmetric functions and P-partitions; 6 The RSK correspondence; 7 Jeu de taquin and the plactic monoid; 8 The Frobenius characteristic map and the characters of S_n; 9 The Murnaghan-Nakayama rule; 10 Schur functions as characters of GL_n; 11 Hall-Littlewood polynomials and the charge statistic; 12 The Littlewood-Richardson rule and its three meanings.

## Sources in the plan

Stanley, Enumerative Combinatorics, Volume 2 (1999); Sagan, The Symmetric Group (2nd ed., 2001); Fulton, Young Tableaux (1997).

### Recent research in the plan

The shuffle conjecture on diagonal harmonics was proved by Carlsson and Mellit (2018). A proof of the Stanley-Stembridge conjecture on the e-positivity of chromatic symmetric functions of unit interval graphs was posted by Hikita in 2024. Deciding the positivity of Kronecker coefficients is NP-hard (Ikenmeyer, Mulmuley and Walter, 2017), and occurrence obstructions cannot separate the permanent from the determinant in geometric complexity theory (Bürgisser, Ikenmeyer and Panova, 2019). A combinatorial rule for the Kronecker coefficients and for plethysm coefficients is still open, and the question of which such coefficients are counted by a #P function drives a line of work by Pak and coauthors.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Combinatorics/Young` (`YoungDiagram.lean`, `SemistandardTableau.lean`), `Mathlib/RingTheory/MvPolynomial/Symmetric` (including `FundamentalTheorem.lean`, `NewtonIdentities.lean`), `Mathlib/RepresentationTheory`; Schur functions and RSK have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
