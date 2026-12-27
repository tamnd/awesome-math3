# G19 Étale Cohomology

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G19

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [G14 Cohomology of Schemes](../volumes/G14-cohomology-of-schemes.md).

Read next: [A26 Representations of Finite Groups of Lie Type](../volumes/A26-finite-groups-of-lie-type.md), [T12 Galois Representations](../volumes/T12-galois-representations.md), [X9 Motives](../volumes/X9-motives.md).

## Why read it

Weil saw that the numbers of points of a variety over finite fields would follow from a cohomology theory with a Lefschetz fixed point formula. This volume builds that theory, étale cohomology, and you will use it to count points and to prove that the zeta function of a variety is rational.

**Milestone.** The Grothendieck-Lefschetz trace formula, with the rationality of the zeta function of a variety over a finite field as its corollary.

## Chapters in the plan

1 Étale morphisms; 2 Sites and the étale topology; 3 Étale sheaves and their cohomology; 4 Galois cohomology as étale cohomology of a point; 5 The cohomology of curves; 6 The proper base change theorem; 7 Smooth base change and purity; 8 Poincaré duality; 9 l-adic sheaves; 10 The Lefschetz trace formula; 11 The Weil conjectures, and Deligne's proof of the Riemann hypothesis in outline.

## Sources in the plan

Milne, Étale Cohomology (1980); Milne, Lectures on Étale Cohomology (online); Freitag and Kiehl, Étale Cohomology and the Weil Conjecture (1988); Deligne, SGA 4½ (1977).

### Recent research in the plan

The pro-étale site (Bhatt and Scholze, 2015). Diamonds and the étale cohomology of perfectoid spaces (Scholze). The geometrization of the local Langlands correspondence (Fargues and Scholze, 2021). Étale sites, the pro-étale site and l-adic cohomology in Mathlib.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/AlgebraicGeometry/Sites` (`Etale.lean`, `Proetale.lean`, `ElladicCohomology.lean`), `Mathlib/AlgebraicGeometry/Morphisms/Etale.lean`, `Mathlib/CategoryTheory/Sites`. There is no proper base change and no trace formula.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
