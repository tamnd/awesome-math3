# T16 Arithmetic of Elliptic Curves

This page in Vietnamese: [Tiếng Việt](../vi/volumes/T16-arithmetic-of-elliptic-curves.md).

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T16

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [T4 Elliptic Curves](../volumes/T4-elliptic-curves.md), [T6 Class Field Theory](../volumes/T6-class-field-theory.md).

Read next: [T15 Iwasawa Theory](../volumes/T15-iwasawa-theory.md), [T20 Arithmetic Statistics](../volumes/T20-arithmetic-statistics.md).

## Why read it

T4 proves Mordell's theorem over $\mathbb{Q}$ by hand. This volume does it over every number field with Galois cohomology, and studies the groups that measure the failure of the local-global principle: the Selmer and Tate-Shafarevich groups. These are the objects of the Birch and Swinnerton-Dyer conjecture, of Iwasawa theory and of arithmetic statistics.

**Milestone.** The weak Mordell-Weil theorem through Selmer groups: for an elliptic curve $E$ over a number field $K$, the $n$-Selmer group is finite and sits in an exact sequence $0 \to E(K)/nE(K) \to \mathrm{Sel}_n(E/K) \to \text{Ш}(E/K)[n] \to 0$.

## Start here

The books that most chapters of this volume cite.

- [Advanced Topics in the Arithmetic of Elliptic Curves](https://doi.org/10.1007/978-1-4612-0851-8) - Joseph H. Silverman, 1994, book, Springer. The second volume of Silverman, with elliptic and modular functions, complex multiplication, elliptic surfaces, Néron models and the Tate curve.

## Chapters in the plan

1 Weierstrass equations over any field and the j-invariant; 2 Reduction modulo $p$: good, multiplicative and additive; 3 Formal groups; 4 Elliptic curves over local fields and the Néron-Ogg-Shafarevich criterion; 5 Tate's algorithm and the conductor; 6 Galois cohomology and the weak Mordell-Weil theorem; 7 Selmer and Tate-Shafarevich groups; 8 Descent by isogeny in practice; 9 The Cassels-Tate pairing; 10 The Tate curve; 11 Complex multiplication and the main theorem of CM; 12 L-functions, Gross-Zagier and Kolyvagin: statements.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Advanced Topics in the Arithmetic of Elliptic Curves](https://doi.org/10.1007/978-1-4612-0851-8) - Joseph H. Silverman, 1994, book, Springer. The second volume of Silverman, with elliptic and modular functions, complex multiplication, elliptic surfaces, Néron models and the Tate curve.
- [Random maximal isotropic subspaces and Selmer groups](https://doi.org/10.1090/S0894-0347-2011-00710-8) - Bjorn Poonen and Eric Rains, 2012, article, Journal of the American Mathematical Society. Models the p-Selmer group of an elliptic curve as the intersection of two random maximal isotropic subspaces, and predicts its distribution.
- [A majority of elliptic curves over Q satisfy the Birch and Swinnerton-Dyer conjecture](https://arxiv.org/abs/1407.1826) - Manjul Bhargava, Christopher Skinner and others, 2014, preprint (free). Joins the average size of Selmer groups with Iwasawa main conjectures to prove the rank part of the Birch and Swinnerton-Dyer conjecture for most elliptic curves.

## Sources in the plan

Silverman, The Arithmetic of Elliptic Curves (2009); Silverman, Advanced Topics in the Arithmetic of Elliptic Curves (1994); Cassels, Lectures on Elliptic Curves (1991).

### Recent research in the plan

The average size of 2-Selmer groups (Bhargava and Shankar, 2015) and the proof that a positive proportion of elliptic curves satisfy the rank part of the Birch and Swinnerton-Dyer conjecture (Bhargava, Skinner and Zhang, 2014) (T20); the Poonen-Rains model of Selmer groups (2012); the distribution of 2-Selmer groups in quadratic twist families and Goldfeld's conjecture for congruent numbers (Smith); elliptic curves of large rank, up to the curve of rank at least 29 of Elkies and Klagsbrun (2024).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/AlgebraicGeometry/EllipticCurve` (`Reduction.lean`, `Jacobian`, `ModelsWithJ.lean`, `VariableChange.lean`, `LFunction.lean`), `Mathlib/RepresentationTheory/Homological/GroupCohomology`. Selmer groups are not in Mathlib.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
