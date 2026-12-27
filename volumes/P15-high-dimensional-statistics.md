# P15 High-Dimensional Statistics

[Awesome Math 3.0](../README.md) / [Probability and statistics](../shelves/P-probability-and-statistics.md) / P15

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [P7 Mathematical Statistics](../volumes/P7-mathematical-statistics.md).

## Why read it

Modern data often have more variables than observations, and classical asymptotics then break. This volume shows what can still be estimated when the truth is sparse or of low rank, with matching lower bounds, and it ends at a new kind of question: when is a statistically possible task impossible for efficient algorithms?

**Milestone.** The statistical and computational gap for sparse principal components (Berthet and Rigollet, 2013): the detection threshold that an efficient algorithm can reach is worse than the information-theoretic one, unless planted clique is easy.

## Chapters in the plan

1 Linear models when p exceeds n; 2 The lasso and basis pursuit; 3 Restricted eigenvalues and oracle inequalities; 4 Minimax lower bounds in high dimension; 5 Sparse covariance estimation and the graphical lasso; 6 Low-rank matrix estimation and matrix completion; 7 The debiased lasso and inference; 8 Nonparametric least squares and local complexity; 9 Approximate message passing; 10 Interpolation and benign overfitting; 11 The low-degree method and computational lower bounds; 12 Sparse principal components and the statistical and computational gap.

## Sources in the plan

Wainwright, High-Dimensional Statistics (2019); Bühlmann and van de Geer, Statistics for High-Dimensional Data (2011); Giraud, Introduction to High-Dimensional Statistics (2nd ed., 2021).

### Recent research in the plan

Candès and Recht (2009) and Candès and Tao (2010) proved that matrix completion by convex optimization reaches near-optimal sample size. Bayati and Montanari (2011) proved the state evolution of approximate message passing, which gives the exact asymptotic risk of the lasso. Javanmard and Montanari, van de Geer and others, and Zhang and Zhang (2014) built confidence intervals from the debiased lasso. Bartlett, Long, Lugosi and Tsigler (2020) found when interpolating least squares generalizes. Hopkins (2018) and others developed the low-degree method for computational lower bounds. Buhai, Hsieh, Jain and Kothari (preprint, 2025) proved that the quasi-polynomial form of the low-degree conjecture is false. For which problems the low-degree prediction is correct is open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
