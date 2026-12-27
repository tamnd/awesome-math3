# P9 Random Matrices

This page in Vietnamese: [Tiếng Việt](../vi/volumes/P9-random-matrices.md).

[Awesome Math 3.0](../README.md) / [Probability and statistics](../shelves/P-probability-and-statistics.md) / P9

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [P8 High-Dimensional Probability](../volumes/P8-high-dimensional-probability.md), [N5 Complex Analysis](../volumes/N5-complex-analysis.md).

Read next: [T18 The Riemann Zeta Function](../volumes/T18-riemann-zeta-function.md), [P13 Interacting Particles and KPZ Universality](../volumes/P13-kpz-universality.md).

## Why read it

The eigenvalues of a large random matrix follow laws that do not depend on the law of the entries, and the same laws appear in nuclear physics, in the zeros of the zeta function and in growth models. This volume proves the global laws and brings you to the central result of the field since 2010: local universality.

**Milestone.** Bulk universality for Wigner matrices (Erdős, Schlein and Yau; Tao and Vu; around 2011): the local eigenvalue statistics in the bulk of the spectrum are those of the Gaussian ensembles, by the local semicircle law and Dyson Brownian motion.

## Start here

The books that most chapters of this volume cite.

- [Topics in Random Matrix Theory](https://terrytao.files.wordpress.com/2011/02/matrix-book.pdf) - Terence Tao, 2012, book (free), American Mathematical Society. [doi](https://doi.org/10.1090/gsm/132). A free draft of a graduate text that starts with concentration of measure and the operator norm, then proves the semicircle and circular laws and gives the main ideas of local universality.
- [A Dynamical Approach to Random Matrix Theory](https://doi.org/10.1090/cln/028) - László Erdős and Horng-Tzer Yau, 2017, book, American Mathematical Society. Lecture notes that prove local laws and the universality of local eigenvalue statistics for Wigner matrices with Dyson Brownian motion, in a three step method with full proofs.
- [An Introduction to Random Matrices](https://doi.org/10.1017/cbo9780511801334) - Greg W. Anderson, Alice Guionnet and others, 2009, book, Cambridge University Press. A graduate text that proves the semicircle law, the Tracy and Widom limits and large deviations for Wigner and Gaussian ensembles, and adds free probability and the stochastic calculus that the proofs use.

## Chapters in the plan

1 The Wigner semicircle law by moments; 2 The Stieltjes transform; 3 The Marchenko-Pastur law; 4 Gaussian ensembles and their determinantal structure; 5 Orthogonal polynomials and the sine kernel; 6 The Tracy-Widom distribution; 7 Free probability; 8 The circular law; 9 The local semicircle law; 10 Dyson Brownian motion; 11 Bulk universality.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Topics in Random Matrix Theory](https://terrytao.files.wordpress.com/2011/02/matrix-book.pdf) - Terence Tao, 2012, book (free), American Mathematical Society. [doi](https://doi.org/10.1090/gsm/132). A free draft of a graduate text that starts with concentration of measure and the operator norm, then proves the semicircle and circular laws and gives the main ideas of local universality.
- [An Introduction to Random Matrices](https://doi.org/10.1017/cbo9780511801334) - Greg W. Anderson, Alice Guionnet and others, 2009, book, Cambridge University Press. A graduate text that proves the semicircle law, the Tracy and Widom limits and large deviations for Wigner and Gaussian ensembles, and adds free probability and the stochastic calculus that the proofs use.
- [A Dynamical Approach to Random Matrix Theory](https://doi.org/10.1090/cln/028) - László Erdős and Horng-Tzer Yau, 2017, book, American Mathematical Society. Lecture notes that prove local laws and the universality of local eigenvalue statistics for Wigner matrices with Dyson Brownian motion, in a three step method with full proofs.

## Sources in the plan

Anderson, Guionnet and Zeitouni, An Introduction to Random Matrices (2010); Erdős and Yau, A Dynamical Approach to Random Matrix Theory (2017); Tao, Topics in Random Matrix Theory (2012).

### Recent research in the plan

Tao and Vu (2010) proved the circular law under a second moment. Tikhomirov (2020) proved that a random n by n sign matrix is singular with probability (1/2 + o(1))^n. Bordenave and Collins (2019) proved strong convergence for random permutation matrices, and Hide and Magee (2023) used strong convergence to show that random covers of hyperbolic surfaces have near-optimal spectral gap. Cipolloni, Erdős and Schröder proved eigenstate thermalization for Wigner matrices (2021). Delocalization of eigenvectors of random band matrices in the expected range of band widths was proved in work of 2024 and 2025.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/LinearAlgebra/Matrix/Hermitian.lean`, `Mathlib/Analysis/Matrix/Spectrum.lean`; random matrices have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
