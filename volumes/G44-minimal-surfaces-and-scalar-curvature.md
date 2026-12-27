# G44 Minimal Surfaces and Scalar Curvature

This page in Vietnamese: [Tiếng Việt](../vi/volumes/G44-minimal-surfaces-and-scalar-curvature.md).

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G44

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [G8 Riemannian Geometry](../volumes/G8-riemannian-geometry.md), [N20 Geometric Measure Theory](../volumes/N20-geometric-measure-theory.md).

## Why read it

A soap film takes the shape of least area, and such minimal surfaces carry information about the space around them. This volume teaches you to find minimal surfaces by min-max methods, to solve the Willmore conjecture with them, and to use stable minimal surfaces to show that some manifolds carry no metric of positive scalar curvature, up to the positive mass theorem of general relativity.

**Milestone.** The Willmore conjecture (Marques and Neves, 2014): every torus immersed in R^3 has Willmore energy, the integral of the square of the mean curvature, at least 2π^2.

## Start here

The books that most chapters of this volume cite.

- [Geometric Relativity](https://doi.org/10.1090/gsm/201) - Dan A. Lee, 2019, book, American Mathematical Society. A graduate text on scalar curvature and general relativity, with the proofs of the positive mass theorem by stable minimal hypersurfaces and by spinors, and the Penrose inequality.
- **A Survey of Minimal Surfaces** - Robert Osserman, 1986, book, Dover Publications. A short classical account of minimal surfaces in R^3 and R^n, with the Weierstrass representation, the Gauss map, Bernstein's theorem and complete surfaces of finite total curvature.

## Chapters in the plan

1 The Weierstrass representation and the classical minimal surfaces; 2 Bernstein's theorem in R^3; 3 Stability and Schoen's curvature estimate; 4 Embedded minimal surfaces in R^3: the theory of Colding and Minicozzi, in outline; 5 Min-max for area: the Almgren-Pitts theory applied, and the width; 6 The Willmore conjecture; 7 The volume spectrum and Yau's conjecture; 8 Lawson's conjecture (Brendle); 9 Scalar curvature and stable minimal hypersurfaces (Schoen and Yau); 10 The positive mass theorem; 11 The Yamabe problem; 12 μ-bubbles and the topology of manifolds of positive scalar curvature.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- **A Survey of Minimal Surfaces** - Robert Osserman, 1986, book, Dover Publications. A short classical account of minimal surfaces in R^3 and R^n, with the Weierstrass representation, the Gauss map, Bernstein's theorem and complete surfaces of finite total curvature.
- [Geometric Relativity](https://doi.org/10.1090/gsm/201) - Dan A. Lee, 2019, book, American Mathematical Society. A graduate text on scalar curvature and general relativity, with the proofs of the positive mass theorem by stable minimal hypersurfaces and by spinors, and the Penrose inequality.
- [Four Lectures on Scalar Curvature](https://arxiv.org/abs/1908.10612) - Misha Gromov, 2023, chapter (free), Perspectives in Scalar Curvature, Volume 1. [doi](https://doi.org/10.1142/9789811273223_0001). Long lectures that collect the methods for scalar curvature, with Dirac operators and index theory next to minimal hypersurfaces and mu-bubbles.

## Sources in the plan

Colding and Minicozzi, A Course in Minimal Surfaces (2011); Osserman, A Survey of Minimal Surfaces (1986); Lee, Geometric Relativity (2019); Gromov, Four lectures on scalar curvature (2023).

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Four Lectures on Scalar Curvature](https://arxiv.org/abs/1908.10612) - Misha Gromov, 2023, chapter (free), Perspectives in Scalar Curvature, Volume 1. [doi](https://doi.org/10.1142/9789811273223_0001). Long lectures that collect the methods for scalar curvature, with Dirac operators and index theory next to minimal hypersurfaces and mu-bubbles.

### Recent research in the plan

The Willmore conjecture (Marques and Neves, 2014). Embedded minimal tori in S^3 are Clifford tori (Brendle, 2013). The Weyl law for the volume spectrum (Liokumovich, Marques and Neves, 2018), density of minimal hypersurfaces for generic metrics (Irie, Marques and Neves, 2018) and their equidistribution (Marques, Neves and Song, 2019). Infinitely many minimal hypersurfaces in every closed manifold of dimension 3 to 7, Yau's conjecture (Song, 2023). The multiplicity one conjecture of min-max theory (Zhou, 2020) and the Allen-Cahn approach in dimension 3 (Chodosh and Mantoulidis, 2020). Generalized soap bubbles and the topology of manifolds with positive scalar curvature (Chodosh and Li, 2024), and the stable Bernstein theorem in R^4 (Chodosh and Li). Gromov's conjectures on scalar curvature, for example the bounds on the width of bands, are not proved in general. Preprints of OpenAI of September and October 2026, not refereed, claim two others, on Urysohn width and on simplicial volume.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/MeasureTheory/Measure/Hausdorff.lean`. Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
