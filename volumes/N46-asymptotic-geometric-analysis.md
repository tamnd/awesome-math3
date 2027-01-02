# N46 Asymptotic Geometric Analysis

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N46-asymptotic-geometric-analysis.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N46

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [P8 High-Dimensional Probability](../volumes/P8-high-dimensional-probability.md), [N20 Geometric Measure Theory](../volumes/N20-geometric-measure-theory.md).

## Why read it

In high dimension, convex bodies and normed spaces become regular: most sections of a cube look like a ball, and most of the mass of a convex body lies near one shell. This volume studies these effects, the inequalities that drive them, and the stochastic localization method that in 2024 resolved Bourgain's slicing problem.

**Milestone.** Klartag's central limit theorem for convex bodies (2007): most one-dimensional marginals of the uniform measure on an isotropic convex body in high dimension are close to Gaussian.

## Start here

The books that most chapters of this volume cite.

- [Asymptotic Geometric Analysis, Part II](https://doi.org/10.1090/surv/261) - Shiri Artstein-Avidan, Apostolos Giannopoulos and others, 2021, book, American Mathematical Society. Continues Part I with functional inequalities, log-concave measures, the slicing and thin shell problems, and the duality and transport methods that the recent research of the volume uses.
- [Asymptotic Geometric Analysis, Part I](https://doi.org/10.1090/surv/202) - Shiri Artstein-Avidan, Apostolos Giannopoulos and others, 2015, book, American Mathematical Society. Builds the core of the subject from convex bodies, the Brunn-Minkowski inequality and concentration of measure to the Dvoretzky theorem and the reverse Santalo and Brunn-Minkowski inequalities.
- [Geometry of Isotropic Convex Bodies](https://doi.org/10.1090/surv/196) - Silouanos Brazitikos, Apostolos Giannopoulos and others, 2014, book, American Mathematical Society. Gives the isotropic position, the slicing problem, the thin shell estimate and the central limit theorem for convex bodies, with complete proofs of the bounds known up to 2014.

## Chapters in the plan

1 Convex bodies and the Brunn-Minkowski inequality; 2 Concentration of measure; 3 Dvoretzky's theorem; 4 The Banach-Mazur distance and John's ellipsoid; 5 Log-concave measures; 6 Brascamp-Lieb inequalities; 7 The central limit theorem for convex bodies; 8 The KLS conjecture and stochastic localization; 9 The slicing problem; 10 The Mahler conjecture; 11 Stability of geometric and functional inequalities; 12 Functional equations: Cauchy's equation and characterizations of the Legendre and Fourier transforms; 13 Isoperimetric and Sobolev inequalities by transport.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Geometry of Isotropic Convex Bodies](https://doi.org/10.1090/surv/196) - Silouanos Brazitikos, Apostolos Giannopoulos and others, 2014, book, American Mathematical Society. Gives the isotropic position, the slicing problem, the thin shell estimate and the central limit theorem for convex bodies, with complete proofs of the bounds known up to 2014.
- [Asymptotic Geometric Analysis, Part I](https://doi.org/10.1090/surv/202) - Shiri Artstein-Avidan, Apostolos Giannopoulos and others, 2015, book, American Mathematical Society. Builds the core of the subject from convex bodies, the Brunn-Minkowski inequality and concentration of measure to the Dvoretzky theorem and the reverse Santalo and Brunn-Minkowski inequalities.
- [Asymptotic Geometric Analysis, Part II](https://doi.org/10.1090/surv/261) - Shiri Artstein-Avidan, Apostolos Giannopoulos and others, 2021, book, American Mathematical Society. Continues Part I with functional inequalities, log-concave measures, the slicing and thin shell problems, and the duality and transport methods that the recent research of the volume uses.
- [A central limit theorem for convex sets](https://arxiv.org/abs/math/0605014) - B. Klartag, 2007, article (free), Inventiones mathematicae. [doi](https://doi.org/10.1007/s00222-006-0028-8). Proves that most one-dimensional marginals of the uniform measure on a high-dimensional convex body are close to Gaussian, and shows how convexity can replace independence.

## Sources in the plan

Artstein-Avidan, Giannopoulos and Milman, *Asymptotic Geometric Analysis*, Part I (2015) and Part II (2021); Ledoux, *The Concentration of Measure Phenomenon* (2001); Brazitikos, Giannopoulos, Valettas and Vritsiou, *Geometry of Isotropic Convex Bodies* (2014).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Apostolos Giannopoulos** - Volumes: [N46](../volumes/N46-asymptotic-geometric-analysis.md), [G42](../volumes/G42-asymptotic-convex-geometry.md). Cited works: 3.
- **Shiri Artstein-Avidan** - Volumes: [N46](../volumes/N46-asymptotic-geometric-analysis.md), [G16](../volumes/G16-symplectic-geometry.md), [G42](../volumes/G42-asymptotic-convex-geometry.md). Cited works: 3.
- **Vitali Milman** - Volumes: [N46](../volumes/N46-asymptotic-geometric-analysis.md), [G42](../volumes/G42-asymptotic-convex-geometry.md). Cited works: 2.

## Recent research in the plan

Klartag (Inventiones, 2007): the central limit theorem for convex bodies. Bennett, Carbery, Christ and Tao (GAFA, 2008): finiteness of Brascamp-Lieb constants. Figalli, Maggi and Pratelli (Inventiones, 2010): quantitative isoperimetric inequality by transport. Eldan (GAFA, 2013): stochastic localization. Iriyeh and Shibata (Duke, 2020): the Mahler conjecture for symmetric bodies in ℝ^3. Chen (GAFA, 2021): an almost constant bound in the KLS conjecture. Figalli and Zhang (2022): sharp stability for the Sobolev inequality. Klartag (2023): logarithmic bounds for the KLS and slicing problems. Guan (2024): a bound on the stochastic localization process. Klartag and Lehec (preprint, December 2024): resolution of Bourgain's slicing problem.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Convex`, `Mathlib/MeasureTheory/Measure/Lebesgue`; little support for convex bodies in high dimension.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
