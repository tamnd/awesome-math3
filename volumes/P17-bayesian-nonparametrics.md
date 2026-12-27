# P17 Bayesian Nonparametrics

This page in Vietnamese: [Tiếng Việt](../vi/volumes/P17-bayesian-nonparametrics.md).

[Awesome Math 3.0](../README.md) / [Probability and statistics](../shelves/P-probability-and-statistics.md) / P17

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [P4 Stochastic Processes](../volumes/P4-stochastic-processes.md), [P7 Mathematical Statistics](../volumes/P7-mathematical-statistics.md).

## Why read it

A Bayesian with an infinite-dimensional model puts a prior on functions or on distributions. This volume builds such priors (Dirichlet and Gaussian processes) and asks the frequentist question: does the posterior concentrate on the truth, how fast, and can its credible sets be trusted as confidence sets?

**Milestone.** Posterior contraction rates (Ghosal, Ghosh and van der Vaart, 2000) and the frequentist coverage of adaptive credible sets under self-similarity (Szabó, van der Vaart and van Zanten, 2015).

## Start here

The books that most chapters of this volume cite.

- [Bayesian Non-linear Statistical Inverse Problems](https://doi.org/10.4171/zlam/30) - Richard Nickl, 2023, book, EMS Press. Lecture notes on Gaussian process priors for inverse problems with partial differential equations, with posterior consistency, contraction rates and Bernstein-von Mises results.
- [Fundamentals of Nonparametric Bayesian Inference](https://doi.org/10.1017/9781139029834) - Subhashis Ghosal and Aad van der Vaart, 2017, book, Cambridge University Press. A graduate text on Dirichlet processes, Gaussian process priors, posterior consistency and contraction rates, adaptation and Bernstein-von Mises theorems.
- [Mathematical Foundations of Infinite-Dimensional Statistical Models](https://doi.org/10.1017/CBO9781107337862) - Evarist Giné and Richard Nickl, 2015, book, Cambridge University Press. Gives the empirical process, Gaussian process and function space tools for nonparametric statistics, then uses them for minimax rates, adaptation and confidence sets.

## Chapters in the plan

1 Priors on function spaces; 2 The Dirichlet process; 3 Stick breaking and the Chinese restaurant process; 4 Mixture models and clustering; 5 Gaussian process priors; 6 Posterior consistency: the theorems of Doob and Schwartz; 7 Inconsistency: the examples of Diaconis and Freedman; 8 Contraction rates; 9 Adaptation; 10 Nonparametric Bernstein-von Mises theorems; 11 Bayesian inverse problems; 12 Credible sets as confidence sets.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Mathematical Foundations of Infinite-Dimensional Statistical Models](https://doi.org/10.1017/CBO9781107337862) - Evarist Giné and Richard Nickl, 2015, book, Cambridge University Press. Gives the empirical process, Gaussian process and function space tools for nonparametric statistics, then uses them for minimax rates, adaptation and confidence sets.
- [Fundamentals of Nonparametric Bayesian Inference](https://doi.org/10.1017/9781139029834) - Subhashis Ghosal and Aad van der Vaart, 2017, book, Cambridge University Press. A graduate text on Dirichlet processes, Gaussian process priors, posterior consistency and contraction rates, adaptation and Bernstein-von Mises theorems.
- [Bayesian Non-linear Statistical Inverse Problems](https://doi.org/10.4171/zlam/30) - Richard Nickl, 2023, book, EMS Press. Lecture notes on Gaussian process priors for inverse problems with partial differential equations, with posterior consistency, contraction rates and Bernstein-von Mises results.
- [Rates of contraction of posterior distributions based on Gaussian process priors](https://doi.org/10.1214/009053607000000613) - A. W. van der Vaart and J. H. van Zanten, 2008, article (free), The Annals of Statistics. Links posterior contraction rates for Gaussian process priors to the small ball probability and the reproducing kernel Hilbert space of the prior.

## Sources in the plan

Ghosal and van der Vaart, Fundamentals of Nonparametric Bayesian Inference (2017); Giné and Nickl, Mathematical Foundations of Infinite-Dimensional Statistical Models (2016); Nickl, Bayesian Non-linear Statistical Inverse Problems (2023).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Richard Nickl** - Volumes: [P17](../volumes/P17-bayesian-nonparametrics.md). Cited works: 2.

### Recent research in the plan

van der Vaart and van Zanten (2008) found contraction rates of Gaussian process priors through their reproducing kernel Hilbert spaces. Castillo and Nickl (2013, 2014) proved nonparametric Bernstein-von Mises theorems in weak topologies. Szabó, van der Vaart and van Zanten (2015) proved coverage of adaptive credible sets under self-similarity. Stuart (2010) set Bayesian inverse problems on function space, and Nickl (2023) proved frequentist guarantees for nonlinear inverse problems with PDE constraints. Guarantees for variational approximations of the posterior are an active field.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
