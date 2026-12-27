# G32 Knot Homology

This page in Vietnamese: [Tiếng Việt](../vi/volumes/G32-knot-homology.md).

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G32

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [G21 Gauge Theory](../volumes/G21-gauge-theory.md), [A10 Homological Algebra](../volumes/A10-homological-algebra.md).

## Why read it

The Jones polynomial is the Euler characteristic of a chain complex, and the homology of that complex knows more than the polynomial. This volume builds Khovanov homology and knot Floer homology, and you will use them to compute the slice genus of torus knots and to see why the Conway knot is not slice.

**Milestone.** Rasmussen's proof of the Milnor conjecture: the slice genus of the torus knot T(p,q) is (p-1)(q-1)/2, proved with the s-invariant from Khovanov homology.

## Start here

The books that most chapters of this volume cite.

- [Grid Homology for Knots and Links](https://doi.org/10.1090/surv/208) - Peter Ozsváth, András Stipsicz and others, 2015, book, American Mathematical Society. Builds knot Floer homology from grid diagrams by counting rectangles, proves its invariance by combinatorics, and uses the tau invariant to bound the slice genus, which gives chapters 5 and 6.
- [An Introduction to Knot Theory](https://doi.org/10.1007/978-1-4612-0691-0) - W. B. Raymond Lickorish, 1997, book, Springer. A graduate text on knots and links with Seifert surfaces, the Jones, Alexander, Conway, HOMFLY and Kauffman polynomials, signatures and slice knots, surgery on S^3 and quantum invariants of 3-manifolds.

## Chapters in the plan

1 From the Jones polynomial to Khovanov homology; 2 Invariance under Reidemeister moves; 3 Lee's deformation and the Rasmussen invariant; 4 The slice genus of torus knots; 5 Grid homology: knot Floer homology made combinatorial; 6 What knot Floer homology detects: genus, fibredness and the τ invariant; 7 Khovanov-Rozansky homology and the HOMFLYPT polynomial; 8 Spectral sequences to Floer homologies; 9 Detection theorems: the unknot and the trefoils; 10 The Conway knot is not slice; 11 A stable homotopy type for Khovanov homology; 12 Skein lasagna modules and invariants of 4-manifolds.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [An Introduction to Knot Theory](https://doi.org/10.1007/978-1-4612-0691-0) - W. B. Raymond Lickorish, 1997, book, Springer. A graduate text on knots and links with Seifert surfaces, the Jones, Alexander, Conway, HOMFLY and Kauffman polynomials, signatures and slice knots, surgery on S^3 and quantum invariants of 3-manifolds.
- [Grid Homology for Knots and Links](https://doi.org/10.1090/surv/208) - Peter Ozsváth, András Stipsicz and others, 2015, book, American Mathematical Society. Builds knot Floer homology from grid diagrams by counting rectangles, proves its invariance by combinatorics, and uses the tau invariant to bound the slice genus, which gives chapters 5 and 6.
- [On Khovanov's categorification of the Jones polynomial](https://arxiv.org/abs/math/0201043) - Dror Bar-Natan, 2002, article (free), Algebraic & Geometric Topology. [doi](https://doi.org/10.2140/agt.2002.2.337). Explains Khovanov homology through the cube of resolutions, computes it by program for all prime knots up to 11 crossings, and shows that it separates knots that the Jones polynomial does not separate.
- [Khovanov homology and the slice genus](https://arxiv.org/abs/math/0402131) - Jacob Rasmussen, 2010, article (free), Inventiones Mathematicae. [doi](https://doi.org/10.1007/s00222-010-0275-6). Defines the s-invariant from Lee's deformation of Khovanov homology and proves the Milnor conjecture on the slice genus of torus knots by combinatorics, which is the milestone of the volume.
- [The Conway knot is not slice](https://arxiv.org/abs/1808.02923) - Lisa Piccirillo, 2020, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2020.191.2.5). Builds a knot with the same knot trace as the Conway knot and uses the Rasmussen invariant of that knot to prove that the Conway knot is not slice, which is chapter 10.

## Sources in the plan

Ozsváth, Stipsicz and Szabó, Grid Homology for Knots and Links (2015); Bar-Natan, On Khovanov's categorification of the Jones polynomial (2002); Lickorish, An Introduction to Knot Theory (1997).

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [The Conway knot is not slice](https://arxiv.org/abs/1808.02923) - Lisa Piccirillo, 2020, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2020.191.2.5). Builds a knot with the same knot trace as the Conway knot and uses the Rasmussen invariant of that knot to prove that the Conway knot is not slice, which is chapter 10.

### Recent research in the plan

Khovanov homology detects the unknot (Kronheimer and Mrowka, 2011) and the trefoils (Baldwin and Sivek, 2022). A combinatorial description of knot Floer homology (Manolescu, Ozsváth and Sarkar, 2009), and knot Floer homology detects fibred knots (Ni, 2007). A Khovanov stable homotopy type (Lipshitz and Sarkar, 2014). The Conway knot is not slice (Piccirillo, 2020). Skein lasagna modules (Morrison, Walker and Wedrich, 2022) and their use to detect an exotic pair of 4-manifolds (Ren and Willis, 2024). Open: does the Jones polynomial detect the unknot, and is every slice knot ribbon?

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
