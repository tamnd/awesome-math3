# N46 Asymptotic Geometric Analysis

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N46

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [P8 High-Dimensional Probability](../volumes/P8-high-dimensional-probability.md), [N20 Geometric Measure Theory](../volumes/N20-geometric-measure-theory.md).

## Why read it

In high dimension, convex bodies and normed spaces become regular: most sections of a cube look like a ball, and most of the mass of a convex body lies near one shell. This volume studies these effects, the inequalities that drive them, and the stochastic localization method that in 2024 resolved Bourgain's slicing problem.

**Milestone.** Klartag's central limit theorem for convex bodies (2007): most one-dimensional marginals of the uniform measure on an isotropic convex body in high dimension are close to Gaussian.

## Chapters in the plan

1 Convex bodies and the Brunn-Minkowski inequality; 2 Concentration of measure; 3 Dvoretzky's theorem; 4 The Banach-Mazur distance and John's ellipsoid; 5 Log-concave measures; 6 Brascamp-Lieb inequalities; 7 The central limit theorem for convex bodies; 8 The KLS conjecture and stochastic localization; 9 The slicing problem; 10 The Mahler conjecture; 11 Stability of geometric and functional inequalities; 12 Functional equations: Cauchy's equation and characterizations of the Legendre and Fourier transforms; 13 Isoperimetric and Sobolev inequalities by transport.

## Sources in the plan

Artstein-Avidan, Giannopoulos and Milman, *Asymptotic Geometric Analysis*, Part I (2015) and Part II (2021); Ledoux, *The Concentration of Measure Phenomenon* (2001); Brazitikos, Giannopoulos, Valettas and Vritsiou, *Geometry of Isotropic Convex Bodies* (2014).

### Recent research in the plan

Klartag (Inventiones, 2007): the central limit theorem for convex bodies. Bennett, Carbery, Christ and Tao (GAFA, 2008): finiteness of Brascamp-Lieb constants. Figalli, Maggi and Pratelli (Inventiones, 2010): quantitative isoperimetric inequality by transport. Eldan (GAFA, 2013): stochastic localization. Iriyeh and Shibata (Duke, 2020): the Mahler conjecture for symmetric bodies in ℝ^3. Chen (GAFA, 2021): an almost constant bound in the KLS conjecture. Figalli and Zhang (2022): sharp stability for the Sobolev inequality. Klartag (2023): logarithmic bounds for the KLS and slicing problems. Guan (2024): a bound on the stochastic localization process. Klartag and Lehec (preprint, December 2024): resolution of Bourgain's slicing problem.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Convex`, `Mathlib/MeasureTheory/Measure/Lebesgue`; little support for convex bodies in high dimension.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
