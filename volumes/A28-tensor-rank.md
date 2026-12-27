# A28 Tensor Rank

This page in Vietnamese: [Tiếng Việt](../vi/volumes/A28-tensor-rank.md).

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A28

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [A9 Lie Algebras](../volumes/A9-lie-algebras.md), [G7 Algebraic Varieties](../volumes/G7-algebraic-varieties.md), [D14 Computational Complexity](../volumes/D14-computational-complexity.md).

## Why read it

How fast can you multiply two $n \times n$ matrices? The answer is the rank of one tensor, and no refereed proof gives it. Tensor rank, unlike matrix rank, is hard to compute and behaves badly under limits. This volume brings algebraic geometry and representation theory to the question and reaches the central questions of algebraic complexity.

**Milestone.** The Alexander-Hirschowitz theorem: the generic Waring rank of forms of degree $d$ in $n$ variables is $\lceil \binom{n+d-1}{d} / n \rceil$, except in a short list of cases.

## Start here

The books that most chapters of this volume cite.

- [Geometry and Complexity Theory](https://doi.org/10.1017/9781108183192) - J. M. Landsberg, 2017, book, Cambridge University Press. Studies the complexity of matrix multiplication and the permanent with algebraic geometry and representation theory, at the level of a graduate course.
- [Algebraic Complexity Theory](https://doi.org/10.1007/978-3-662-03338-8) - Peter Bürgisser, Michael Clausen and others, 1997, book, Springer. A book on bilinear complexity, border rank, degeneration and the laser method of Coppersmith and Winograd.

## Chapters in the plan

1 Tensors and their rank; 2 Border rank and degeneration; 3 Strassen's algorithm and the exponent of matrix multiplication; 4 Flattenings and Koszul flattenings: lower bounds; 5 Secant varieties; 6 The symmetries of the matrix multiplication tensor; 7 The laser method; 8 Barriers to the laser method; 9 Symmetric tensors and the Alexander-Hirschowitz theorem; 10 Slice rank and the cap set problem; 11 Geometric complexity theory: permanent versus determinant; 12 Is the exponent 2? What is proved and what is claimed.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Algebraic Complexity Theory](https://doi.org/10.1007/978-3-662-03338-8) - Peter Bürgisser, Michael Clausen and others, 1997, book, Springer. A book on bilinear complexity, border rank, degeneration and the laser method of Coppersmith and Winograd.
- [Geometry and Complexity Theory](https://doi.org/10.1017/9781108183192) - J. M. Landsberg, 2017, book, Cambridge University Press. Studies the complexity of matrix multiplication and the permanent with algebraic geometry and representation theory, at the level of a graduate course.
- [A Refined Laser Method and Faster Matrix Multiplication](https://doi.org/10.1137/1.9781611976465.32) - Josh Alman and Virginia Vassilevska Williams, 2021, paper (free), Proceedings of the 2021 ACM-SIAM Symposium on Discrete Algorithms (SODA). Improves the laser method with a finer analysis of the Coppersmith-Winograd tensor, and gets the bound omega < 2.37286 for the exponent of matrix multiplication.
- [Polynomial interpolation in several variables](https://doi.org/10.1090/jag/1311347) - J. Alexander and A. Hirschowitz, 1995, article, Journal of Algebraic Geometry. Proves which secant varieties of Veronese varieties have the expected dimension, and so gives the generic rank of symmetric tensors.

## Sources in the plan

Landsberg, Tensors: Geometry and Applications (2012); Landsberg, Geometry and Complexity Theory (2017); Bürgisser, Clausen and Shokrollahi, Algebraic Complexity Theory (1997).

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [A Refined Laser Method and Faster Matrix Multiplication](https://doi.org/10.1137/1.9781611976465.32) - Josh Alman and Virginia Vassilevska Williams, 2021, paper (free), Proceedings of the 2021 ACM-SIAM Symposium on Discrete Algorithms (SODA). Improves the laser method with a finer analysis of the Coppersmith-Winograd tensor, and gets the bound omega < 2.37286 for the exponent of matrix multiplication.

### Recent research in the plan

The bound $\omega < 2.37286$ of Alman and Vassilevska Williams (2021) and later improvements by Duan, Wu and Zhou (2023); barriers to the laser method (Ambainis, Filmus and Le Gall, 2015); the cap set bound of Ellenberg and Gijswijt (2017) and its slice rank form (Tao, 2016); a counterexample to Comon's conjecture on symmetric rank (Shitov, 2018); the failure of occurrence obstructions in geometric complexity theory (Bürgisser, Ikenmeyer and Panova, 2019); the asymptotic spectrum of tensors and quantum functionals (Christandl, Vrana and Zuiddam). As of December 2026 no refereed proof gives the value of the exponent. Preprints of OpenAI claim $\omega \le 9/4$ over $\mathbb{C}$ (October 2026) and $\omega = 9/4$ over every field (November 2026).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/LinearAlgebra/TensorProduct`, `Mathlib/LinearAlgebra/Matrix`. Tensor rank is not in Mathlib.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
