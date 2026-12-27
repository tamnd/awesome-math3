# G15 Complex Geometry

This page in Vietnamese: [Tiếng Việt](../vi/volumes/G15-complex-geometry.md).

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G15

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [G6 Riemann Surfaces](../volumes/G6-riemann-surfaces.md), [G11 Characteristic Classes](../volumes/G11-characteristic-classes.md), [N11 Elliptic Equations](../volumes/N11-elliptic-equations.md).

Read next: [N50 Pluripotential Theory and Complex Monge-Ampère Equations](../volumes/N50-pluripotential-theory-complex-monge-ampere.md), [G22 Birational Geometry](../volumes/G22-birational-geometry.md), [G37 Hodge Theory](../volumes/G37-hodge-theory.md), [X5 Mirror Symmetry](../volumes/X5-mirror-symmetry.md), [X11 Combinatorial Hodge Theory](../volumes/X11-combinatorial-hodge-theory.md).

## Why read it

On a compact Kähler manifold, analysis, topology and algebra meet: harmonic forms compute the cohomology, and the cohomology splits by type. This volume proves the Hodge decomposition and the Kodaira theorems, the tools that tell you when a complex manifold is projective.

**Milestone.** The Kodaira embedding theorem: a compact complex manifold with a positive line bundle embeds in projective space.

## Start here

The books that most chapters of this volume cite.

- [Complex Geometry: An Introduction](https://doi.org/10.1007/b137952) - Daniel Huybrechts, 2005, book, Springer-Verlag. A graduate text that goes from complex manifolds and holomorphic bundles through Kähler identities, Hodge decomposition, Lefschetz theorems and Kodaira vanishing and embedding, the order of G15.
- [Hodge Theory and Complex Algebraic Geometry I](https://doi.org/10.1017/CBO9780511615344) - Claire Voisin, 2002, book, Cambridge University Press. Proves the Hodge decomposition and the Lefschetz theorems on compact Kähler manifolds and introduces variations of Hodge structure, the base for chapters 4 to 6 and 11 of G15 and for G37.
- [Differential Analysis on Complex Manifolds](https://doi.org/10.1007/978-1-4757-3946-6) - R. O. Wells, 1980, book, Springer New York. Develops elliptic operators, harmonic theory and the Hodge theorem on compact complex manifolds and ends with the Kodaira embedding theorem, the analytic side of G15.

## Chapters in the plan

1 Complex manifolds; 2 Holomorphic vector bundles; 3 Hermitian and Kähler metrics; 4 The Hodge theorem; 5 The Hodge decomposition; 6 The Lefschetz theorems; 7 Kodaira vanishing; 8 Kodaira embedding; 9 Hermitian bundles, curvature and Chern classes; 10 Yau's solution of the Calabi conjecture (1978), statement and structure; 11 Variations of Hodge structure.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Differential Analysis on Complex Manifolds](https://doi.org/10.1007/978-1-4757-3946-6) - R. O. Wells, 1980, book, Springer New York. Develops elliptic operators, harmonic theory and the Hodge theorem on compact complex manifolds and ends with the Kodaira embedding theorem, the analytic side of G15.
- [Hodge Theory and Complex Algebraic Geometry I](https://doi.org/10.1017/CBO9780511615344) - Claire Voisin, 2002, book, Cambridge University Press. Proves the Hodge decomposition and the Lefschetz theorems on compact Kähler manifolds and introduces variations of Hodge structure, the base for chapters 4 to 6 and 11 of G15 and for G37.
- [Complex Geometry: An Introduction](https://doi.org/10.1007/b137952) - Daniel Huybrechts, 2005, book, Springer-Verlag. A graduate text that goes from complex manifolds and holomorphic bundles through Kähler identities, Hodge decomposition, Lefschetz theorems and Kodaira vanishing and embedding, the order of G15.

## Sources in the plan

Griffiths and Harris, Principles of Algebraic Geometry (1978); Huybrechts, Complex Geometry (2005); Voisin, Hodge Theory and Complex Algebraic Geometry I (2002); Wells, Differential Analysis on Complex Manifolds (1980).

### Recent research in the plan

Kähler-Einstein metrics on Fano manifolds exist exactly when the manifold is K-polystable (Chen, Donaldson and Sun, 2015), the subject of G40. Compact Kähler manifolds that are not homotopy equivalent to any projective manifold (Voisin, 2004), which settle Kodaira's problem. Open: the Hodge conjecture, the subject of G37.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Geometry/Manifold/Complex.lean`. Little support: `Mathlib/RingTheory/Kaehler` is about Kähler differentials, not Kähler metrics.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
