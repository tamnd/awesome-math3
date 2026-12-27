# T19 The Circle Method

This page in Vietnamese: [Tiếng Việt](../vi/volumes/T19-circle-method.md).

[Awesome Math 3.0](../README.md) / [Number theory](../shelves/T-number-theory.md) / T19

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [T3 Analytic Number Theory](../volumes/T3-analytic-number-theory.md), [N13 Harmonic Analysis](../volumes/N13-harmonic-analysis.md).

## Why read it

Is every odd number above 5 a sum of three primes? Is every large number a sum of a bounded number of $k$-th powers? Hardy and Littlewood answered such questions by Fourier analysis on the circle. The method was transformed in 2016 when decoupling, a tool from harmonic analysis, proved Vinogradov's mean value conjecture. This volume teaches the method and that turn.

**Milestone.** The theorem of Bourgain, Demeter and Guth (2016): the main conjecture in Vinogradov's mean value theorem holds in every degree.

## Start here

The books that most chapters of this volume cite.

- [Quantitative Arithmetic of Projective Varieties](https://doi.org/10.1007/978-3-0346-0129-0) - Timothy D. Browning, 2009, book, Birkhäuser. Counts rational points of bounded height on projective varieties, with the dimension growth conjecture and the determinant method next to the circle method.
- [Analytic Methods for Diophantine Equations and Diophantine Inequalities](https://doi.org/10.1017/CBO9780511542893) - H. Davenport and T. D. Browning, 2005, book, Cambridge University Press. The lectures of Davenport on the circle method for forms in many variables, edited by Browning with notes on later work.
- [The Hardy-Littlewood Method](https://doi.org/10.1017/CBO9780511470929) - R. C. Vaughan, 1997, book, Cambridge University Press. The second edition of the text on the circle method, with Waring's problem, the ternary Goldbach problem and Vinogradov's mean value theorem.

## Chapters in the plan

1 Waring's problem and the Hardy-Littlewood method; 2 Weyl sums and Weyl differencing; 3 Major arcs and the singular series; 4 Vinogradov's three primes theorem; 5 Vinogradov's mean value theorem: the classical bounds; 6 Efficient congruencing; 7 Decoupling for the moment curve; 8 Waring's problem today; 9 Forms in many variables and Birch's theorem; 10 The delta method and quadratic forms in four variables; 11 Helfgott's proof of the ternary Goldbach conjecture; 12 Counting rational points on hypersurfaces.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [The Hardy-Littlewood Method](https://doi.org/10.1017/CBO9780511470929) - R. C. Vaughan, 1997, book, Cambridge University Press. The second edition of the text on the circle method, with Waring's problem, the ternary Goldbach problem and Vinogradov's mean value theorem.
- [Analytic Methods for Diophantine Equations and Diophantine Inequalities](https://doi.org/10.1017/CBO9780511542893) - H. Davenport and T. D. Browning, 2005, book, Cambridge University Press. The lectures of Davenport on the circle method for forms in many variables, edited by Browning with notes on later work.
- [Quantitative Arithmetic of Projective Varieties](https://doi.org/10.1007/978-3-0346-0129-0) - Timothy D. Browning, 2009, book, Birkhäuser. Counts rational points of bounded height on projective varieties, with the dimension growth conjecture and the determinant method next to the circle method.
- [Cubic forms in 14 variables](https://doi.org/10.1007/s00222-007-0062-1) - D. R. Heath-Brown, 2007, article, Inventiones Mathematicae. Proves that every cubic form with rational coefficients in 14 variables has a nontrivial rational zero, by the circle method.
- [The ternary Goldbach conjecture is true](https://arxiv.org/abs/1312.7748) - H. A. Helfgott, 2013, preprint (free). The proof that every odd number greater than 5 is the sum of three primes, by the circle method with explicit estimates and a computer check.

## Sources in the plan

Vaughan, The Hardy-Littlewood Method (1997); Davenport, Analytic Methods for Diophantine Equations and Diophantine Inequalities (2005); Browning, Quantitative Arithmetic of Projective Varieties (2009).

### Recent research in the plan

The main conjecture in Vinogradov's mean value theorem, by decoupling (Bourgain, Demeter and Guth, 2016) and, for degree 3 and then all degrees, by efficient congruencing (Wooley); the ternary Goldbach conjecture (Helfgott, 2013); quadratic forms and systems of forms in many variables (Myerson); cubic forms in 14 variables (Heath-Brown, 2007); the dimension growth conjecture for rational points on hypersurfaces; the binary Goldbach conjecture, open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/Analysis/Fourier`, `Mathlib/NumberTheory/SumFourSquares.lean`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
