# X11 Combinatorial Hodge Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/X11-combinatorial-hodge-theory.md).

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X11

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [D13 Posets, Lattices and Matroids](../volumes/D13-posets-lattices-matroids.md), [G15 Complex Geometry](../volumes/G15-complex-geometry.md), [A12 Geometric Representation Theory](../volumes/A12-geometric-representation-theory.md).

## Why read it

Many sequences in combinatorics are log-concave, and for decades nobody knew why. Huh and his coauthors showed that the reason is Hodge theory: the hard Lefschetz theorem and the Hodge-Riemann relations hold for rings built from matroids, with no variety behind them. The same idea, in the hands of Elias and Williamson, proved the positivity of Kazhdan-Lusztig polynomials for all Coxeter groups.

**Milestone.** The theorem of Adiprasito, Huh and Katz (2018): the Chow ring of every matroid satisfies Poincaré duality, the hard Lefschetz theorem and the Hodge-Riemann relations; as a corollary, the coefficients of the characteristic polynomial of a matroid form a log-concave sequence (the Heron-Rota-Welsh conjecture).

## Start here

The books that most chapters of this volume cite.

- [Introduction to Soergel Bimodules](https://doi.org/10.1007/978-3-030-48826-0) - Ben Elias, Shotaro Makisumi and others, 2020, book, Springer. Teaches Soergel bimodules and their diagrammatic calculus from the start, and goes to the Hodge theoretic proof of Kazhdan-Lusztig positivity.

## Chapters in the plan

1 Log-concave sequences in combinatorics; 2 Matroids and their characteristic polynomials; 3 The Kähler package of a smooth projective variety; 4 Huh's proof of Read's conjecture for matroids realizable over a field; 5 Chow rings of matroids and Bergman fans; 6 The Kähler package for matroids (Adiprasito, Huh, Katz); 7 Lorentzian polynomials and Mason's conjecture; 8 Intersection cohomology of matroids and the top-heavy conjecture; 9 Kazhdan-Lusztig polynomials of matroids; 10 Soergel bimodules and the Hodge theory of Elias and Williamson; 11 Open problems.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Introduction to Soergel Bimodules](https://doi.org/10.1007/978-3-030-48826-0) - Ben Elias, Shotaro Makisumi and others, 2020, book, Springer. Teaches Soergel bimodules and their diagrammatic calculus from the start, and goes to the Hodge theoretic proof of Kazhdan-Lusztig positivity.
- [Hodge theory in combinatorics](https://arxiv.org/abs/1705.07960) - Matthew Baker, 2017, article (free), Bulletin of the American Mathematical Society. [doi](https://doi.org/10.1090/bull/1599). An expository account of log-concavity for matroids, Huh's proof of Read's conjecture and the Kähler package of Adiprasito, Huh and Katz, for chapters 1 to 6.
- [Combinatorics and Hodge theory](https://ems.press/books/standalone/273/5393) - June Huh, 2023, paper (free), International Congress of Mathematicians 2022. [doi](https://doi.org/10.4171/ICM2022/205). Huh's ICM lecture on Lorentzian polynomials and on the Hodge theory of matroids, with the top-heavy conjecture, for chapters 6 to 8.

## Sources in the plan

Baker, Hodge theory in combinatorics, Bull. AMS (2018); Huh, Combinatorics and Hodge theory (ICM 2022 proceedings); Elias, Makisumi, Thiel and Williamson, Introduction to Soergel Bimodules (2020).

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Combinatorics and Hodge theory](https://ems.press/books/standalone/273/5393) - June Huh, 2023, paper (free), International Congress of Mathematicians 2022. [doi](https://doi.org/10.4171/ICM2022/205). Huh's ICM lecture on Lorentzian polynomials and on the Hodge theory of matroids, with the top-heavy conjecture, for chapters 6 to 8.

### Recent research in the plan

Huh's proof of Read's conjecture for matroids realizable over a field of characteristic 0 (2012); the Kähler package for matroids (Adiprasito, Huh and Katz, 2018); Lorentzian polynomials (Brändén and Huh, 2020) and the proofs of the strongest form of Mason's conjecture by Anari, Liu, Oveis Gharan and Vinzant and by Brändén and Huh; Lagrangian geometry of matroids (Ardila, Denham and Huh, 2023); the singular Hodge theory of matroids and the top-heavy conjecture (Braden, Huh, Matherne, Proudfoot and Wang); the Hodge theory of Soergel bimodules (Elias and Williamson, 2014); Huh's Fields Medal (2022).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Combinatorics/Matroid`. Chow rings of matroids and Lorentzian polynomials are not in Mathlib; the log-concavity corollary can be stated, the Kähler package with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
