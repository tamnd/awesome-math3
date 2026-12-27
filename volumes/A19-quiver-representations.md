# A19 Quiver Representations

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A19

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [A9 Lie Algebras](../volumes/A9-lie-algebras.md), [A10 Homological Algebra](../volumes/A10-homological-algebra.md).

Read next: [A30 Cluster Algebras](../volumes/A30-cluster-algebras.md).

## Why read it

A quiver is a directed graph; a representation puts a vector space at each vertex and a linear map on each arrow. Gabriel found that the quivers with finitely many indecomposable representations are exactly the Dynkin diagrams of A9. This volume gives the theory that grew from that surprise and is now used across algebra and geometry.

**Milestone.** Gabriel's theorem: a connected quiver has finitely many indecomposable representations if and only if its underlying graph is of type A, D or E, and then the dimension vector is a bijection onto the positive roots.

## Chapters in the plan

1 Quivers, path algebras and representations; 2 Projective and injective representations, and hereditary algebras; 3 Reflection functors; 4 Gabriel's theorem; 5 Euclidean quivers and Kac's theorem; 6 Finite-dimensional algebras as quotients of path algebras; 7 Almost split sequences; 8 The Auslander-Reiten quiver; 9 Tilting modules and the Brenner-Butler theorem; 10 Derived equivalences and Happel's theorem; 11 Tame and wild algebras: Drozd's theorem as a statement; 12 Hall algebras and Ringel's theorem.

## Sources in the plan

Schiffler, Quiver Representations (2014); Assem, Simson and Skowroński, Elements of the Representation Theory of Associative Algebras, volume 1 (2006); Auslander, Reiten and Smalø, Representation Theory of Artin Algebras (1995); Derksen and Weyman, An Introduction to Quiver Representations (2017).

### Recent research in the plan

The positivity of Kac polynomials (Hausel, Letellier and Rodriguez-Villegas, 2013); tau-tilting theory (Adachi, Iyama and Reiten, 2014) and the classification of tau-tilting finite algebras; quantum groups from Hall algebras of complexes (Bridgeland, 2013); stability conditions and wall crossing for quiver representations; cluster categories (A30).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Combinatorics/Quiver`, `Mathlib/LinearAlgebra/RootSystem`. Representations of quivers have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
