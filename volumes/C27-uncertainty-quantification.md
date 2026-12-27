# C27 Uncertainty Quantification

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C27

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [C10 Numerical PDE](../volumes/C10-numerical-pde.md), [C13 Monte Carlo Methods](../volumes/C13-monte-carlo-methods.md).

## Why read it

A simulation is only as good as its inputs, and most inputs are uncertain. Uncertainty quantification studies PDEs with random coefficients and the Bayesian solution of inverse problems in function space, and it proves error bounds that do not grow with the dimension.

**Milestone.** Stuart's theorem: under natural conditions on the forward map, the posterior of a Bayesian inverse problem in function space exists, is unique and depends Lipschitz-continuously on the data in the Hellinger metric.

## Chapters in the plan

1 Sources of uncertainty; 2 Random fields and the Karhunen-Loève expansion; 3 Elliptic PDEs with random coefficients; 4 Multilevel Monte Carlo; 5 Quasi-Monte Carlo for PDEs; 6 Polynomial chaos and stochastic Galerkin methods; 7 Sparse approximation and holomorphy in infinite dimension; 8 Gaussian process surrogates; 9 Bayesian inverse problems; 10 Well-posedness of the posterior; 11 MCMC in function space: the pCN method; 12 Data assimilation and the ensemble Kalman filter.

## Sources in the plan

Sullivan, *Introduction to Uncertainty Quantification* (2015); Stuart, "Inverse problems: a Bayesian perspective" (*Acta Numerica*, 2010); Smith, *Uncertainty Quantification: Theory, Implementation, and Applications* (2014); Lord, Powell and Shardlow, *An Introduction to Computational Stochastic PDEs* (2014).

### Recent research in the plan

Stuart (2010) set Bayesian inverse problems in function space. Cliffe, Giles, Scheichl and Teckentrup (2011) applied multilevel Monte Carlo to elliptic PDEs with random coefficients. Kuo, Schwab and Sloan (2012) proved dimension-free quasi-Monte Carlo rates. Cohen, DeVore and Schwab (2010) proved best n-term rates for parametric PDEs. Cotter, Roberts, Stuart and White (2013) gave the pCN sampler, whose rate does not degrade with the mesh. Iglesias, Law and Stuart (2013) introduced ensemble Kalman inversion. Liu and Wang (2016) introduced Stein variational gradient descent, and transport maps give a further route to sampling posteriors.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/Distributions/Gaussian`, `Mathlib/Probability/Kernel/Posterior.lean`; little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
