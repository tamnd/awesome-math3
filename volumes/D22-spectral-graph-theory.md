# D22 Spectral Graph Theory and Expanders

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D22

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [D16 Pseudorandomness](../volumes/D16-pseudorandomness.md).

## Why read it

The eigenvalues of a graph control how fast random walks mix, how well the graph can be cut and how far it is from random. This volume follows spectral graph theory from Cheeger's inequality to the method of interlacing polynomials, which solved the Kadison-Singer problem of operator theory in 2013.

**Milestone.** The solution of the Kadison-Singer problem (Marcus, Spielman and Srivastava, 2015): Weaver's conjecture KS_2 holds, proved by interlacing families and the multivariate barrier method.

## Chapters in the plan

1 The Laplacian and its quadratic form; 2 Cheeger's inequality; 3 Eigenvalue interlacing and the Alon-Boppana bound; 4 Ramanujan graphs: the Lubotzky-Phillips-Sarnak construction; 5 Friedman's theorem: random regular graphs are almost Ramanujan; 6 Electrical networks and effective resistance; 7 Spectral sparsification; 8 Laplacian solvers in nearly linear time; 9 Real stable polynomials and interlacing families; 10 Bipartite Ramanujan graphs of every degree; 11 High-dimensional expanders; 12 The Kadison-Singer problem.

## Sources in the plan

Spielman, Spectral and Algebraic Graph Theory (book draft, 2019); Chung, Spectral Graph Theory (1997); Lubotzky, High dimensional expanders (Proc. ICM, 2018).

### Recent research in the plan

Marcus, Spielman and Srivastava (2015) built bipartite Ramanujan graphs of every degree and solved the Kadison-Singer problem. Batson, Spielman and Srivastava (2012) proved that every graph has a spectral sparsifier with a linear number of edges. Bordenave (2020) gave a new proof of Friedman's theorem. Anari, Liu, Oveis Gharan and Vinzant (2019) used high-dimensional expanders to prove the Mihail-Vazirani conjecture. Huang (2019) proved the sensitivity conjecture through the spectrum of a signed cube. High-dimensional expanders gave locally testable codes with constant rate, distance and locality and good quantum LDPC codes (2022). As of December 2026 no refereed construction is known of explicit Ramanujan graphs of every degree that are not bipartite; a preprint of OpenAI of September 2026 claims one.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Combinatorics/SimpleGraph/LapMatrix.lean`, `Mathlib/Combinatorics/SimpleGraph/AdjMatrix.lean`, `Mathlib/Analysis/Matrix/Spectrum.lean`, `Mathlib/LinearAlgebra/Matrix/Hermitian.lean`; interlacing families have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
