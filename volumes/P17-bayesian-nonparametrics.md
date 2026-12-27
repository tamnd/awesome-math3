# P17 Bayesian Nonparametrics

[Awesome Math 3.0](../README.md) / [Probability and statistics](../shelves/P-probability-and-statistics.md) / P17

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [P4 Stochastic Processes](../volumes/P4-stochastic-processes.md), [P7 Mathematical Statistics](../volumes/P7-mathematical-statistics.md).

## Why read it

A Bayesian with an infinite-dimensional model puts a prior on functions or on distributions. This volume builds such priors (Dirichlet and Gaussian processes) and asks the frequentist question: does the posterior concentrate on the truth, how fast, and can its credible sets be trusted as confidence sets?

**Milestone.** Posterior contraction rates (Ghosal, Ghosh and van der Vaart, 2000) and the frequentist coverage of adaptive credible sets under self-similarity (Szabó, van der Vaart and van Zanten, 2015).

## Chapters in the plan

1 Priors on function spaces; 2 The Dirichlet process; 3 Stick breaking and the Chinese restaurant process; 4 Mixture models and clustering; 5 Gaussian process priors; 6 Posterior consistency: the theorems of Doob and Schwartz; 7 Inconsistency: the examples of Diaconis and Freedman; 8 Contraction rates; 9 Adaptation; 10 Nonparametric Bernstein-von Mises theorems; 11 Bayesian inverse problems; 12 Credible sets as confidence sets.

## Sources in the plan

Ghosal and van der Vaart, Fundamentals of Nonparametric Bayesian Inference (2017); Giné and Nickl, Mathematical Foundations of Infinite-Dimensional Statistical Models (2016); Nickl, Bayesian Non-linear Statistical Inverse Problems (2023).

### Recent research in the plan

van der Vaart and van Zanten (2008) found contraction rates of Gaussian process priors through their reproducing kernel Hilbert spaces. Castillo and Nickl (2013, 2014) proved nonparametric Bernstein-von Mises theorems in weak topologies. Szabó, van der Vaart and van Zanten (2015) proved coverage of adaptive credible sets under self-similarity. Stuart (2010) set Bayesian inverse problems on function space, and Nickl (2023) proved frequentist guarantees for nonlinear inverse problems with PDE constraints. Guarantees for variational approximations of the posterior are an active field.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
