# T16 Arithmetic of Elliptic Curves

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T16

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [T4 Elliptic Curves](../volumes/T4-elliptic-curves.md), [T6 Class Field Theory](../volumes/T6-class-field-theory.md).

Read next: [T15 Iwasawa Theory](../volumes/T15-iwasawa-theory.md), [T20 Arithmetic Statistics](../volumes/T20-arithmetic-statistics.md).

## Why read it

T4 proves Mordell's theorem over $\mathbb{Q}$ by hand. This volume does it over every number field with Galois cohomology, and studies the groups that measure the failure of the local-global principle: the Selmer and Tate-Shafarevich groups. These are the objects of the Birch and Swinnerton-Dyer conjecture, of Iwasawa theory and of arithmetic statistics.

**Milestone.** The weak Mordell-Weil theorem through Selmer groups: for an elliptic curve $E$ over a number field $K$, the $n$-Selmer group is finite and sits in an exact sequence $0 \to E(K)/nE(K) \to \mathrm{Sel}_n(E/K) \to \text{Ш}(E/K)[n] \to 0$.

## Chapters in the plan

1 Weierstrass equations over any field and the j-invariant; 2 Reduction modulo $p$: good, multiplicative and additive; 3 Formal groups; 4 Elliptic curves over local fields and the Néron-Ogg-Shafarevich criterion; 5 Tate's algorithm and the conductor; 6 Galois cohomology and the weak Mordell-Weil theorem; 7 Selmer and Tate-Shafarevich groups; 8 Descent by isogeny in practice; 9 The Cassels-Tate pairing; 10 The Tate curve; 11 Complex multiplication and the main theorem of CM; 12 L-functions, Gross-Zagier and Kolyvagin: statements.

## Sources in the plan

Silverman, The Arithmetic of Elliptic Curves (2009); Silverman, Advanced Topics in the Arithmetic of Elliptic Curves (1994); Cassels, Lectures on Elliptic Curves (1991).

### Recent research in the plan

The average size of 2-Selmer groups (Bhargava and Shankar, 2015) and the proof that a positive proportion of elliptic curves satisfy the rank part of the Birch and Swinnerton-Dyer conjecture (Bhargava, Skinner and Zhang, 2014) (T20); the Poonen-Rains model of Selmer groups (2012); the distribution of 2-Selmer groups in quadratic twist families and Goldfeld's conjecture for congruent numbers (Smith); elliptic curves of large rank, up to the curve of rank at least 29 of Elkies and Klagsbrun (2024).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/AlgebraicGeometry/EllipticCurve` (`Reduction.lean`, `Jacobian`, `ModelsWithJ.lean`, `VariableChange.lean`, `LFunction.lean`), `Mathlib/RepresentationTheory/Homological/GroupCohomology`. Selmer groups are not in Mathlib.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
