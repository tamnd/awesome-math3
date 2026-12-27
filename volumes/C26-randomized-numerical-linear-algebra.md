# C26 Randomized Numerical Linear Algebra

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C26

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [C3 Numerical Linear Algebra](../volumes/C3-numerical-linear-algebra.md), [P8 High-Dimensional Probability](../volumes/P8-high-dimensional-probability.md).

## Why read it

Random sketches compress a large matrix to a small one that keeps the information we need, and they give the fastest known algorithms for low-rank approximation, least squares and trace estimation. This volume proves why the sketches work, with tools from random matrix theory.

**Milestone.** The Halko-Martinsson-Tropp bound for the randomized range finder: with a Gaussian sketch and a few extra columns, the expected error is within a small factor of the best rank-k error.

## Chapters in the plan

1 Why randomize; 2 Tools from random matrix theory; 3 Trace estimation: Hutchinson and Hutch++; 4 The randomized range finder and randomized SVD; 5 Power iteration and block Krylov methods; 6 Subspace embeddings; 7 Sketch-and-solve and sketch-and-precondition for least squares; 8 CUR and interpolative decompositions; 9 Nyström approximation and randomly pivoted Cholesky; 10 Fast solvers for Laplacian systems; 11 Random perturbation and pseudospectral shattering; 12 Fast matrix multiplication and open problems.

## Sources in the plan

Martinsson and Tropp, "Randomized numerical linear algebra: foundations and algorithms" (*Acta Numerica*, 2020); Halko, Martinsson and Tropp, "Finding structure with randomness" (*SIAM Review*, 2011); Woodruff, *Sketching as a Tool for Numerical Linear Algebra* (2014); Tropp, *An Introduction to Matrix Concentration Inequalities* (2015).

### Recent research in the plan

Halko, Martinsson and Tropp (2011) analysed the randomized SVD, and Martinsson and Tropp (2020) surveyed the field. Clarkson and Woodruff (2013) gave sparse embeddings in input-sparsity time, and Nelson and Nguyen (2013) gave OSNAP. Avron, Maymounkov and Toledo (2010) built Blendenpik for least squares. Musco and Musco (2015) proved gap-free bounds for block Krylov methods. Meyer, Musco, Musco and Woodruff (2021) gave Hutch++. Chen, Epperly, Tropp and Webber introduced randomly pivoted Cholesky. Peng and Vempala (2021) solved sparse linear systems faster than matrix multiplication. Kyng and Sachdeva (2016) gave a simple approximate Gaussian elimination for Laplacians. Banks, Garza-Vargas, Kulkarni and Srivastava proved that the eigenproblem can be solved in nearly matrix multiplication time. The exponent ω of matrix multiplication is below 2.372 by papers from 2023 and 2024. Preprints of OpenAI of October and November 2026, not refereed, claim ω ≤ 9/4 and ω = 9/4.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/InnerProductSpace/SingularValues.lean`, `Mathlib/Probability/Moments/SubGaussian.lean`; no random matrix theory.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
