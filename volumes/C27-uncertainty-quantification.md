# C27 Uncertainty Quantification

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C27-uncertainty-quantification.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C27

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [C10 Numerical PDE](../volumes/C10-numerical-pde.md), [C13 Monte Carlo Methods](../volumes/C13-monte-carlo-methods.md).

## Why read it

A simulation is only as good as its inputs, and most inputs are uncertain. Uncertainty quantification studies PDEs with random coefficients and the Bayesian solution of inverse problems in function space, and it proves error bounds that do not grow with the dimension.

**Milestone.** Stuart's theorem: under natural conditions on the forward map, the posterior of a Bayesian inverse problem in function space exists, is unique and depends Lipschitz-continuously on the data in the Hellinger metric.

## Start here

The books that most chapters of this volume cite.

- [Introduction to Uncertainty Quantification](https://doi.org/10.1007/978-3-319-23395-6) - T. J. Sullivan, 2015, book, Springer. A graduate text that covers Bayesian inverse problems, filtering, orthogonal polynomials and polynomial chaos, sensitivity analysis, Monte Carlo and quadrature, and distributional uncertainty.
- [An Introduction to Computational Stochastic PDEs](https://doi.org/10.1017/CBO9781139017329) - Gabriel J. Lord, Catherine E. Powell and others, 2014, book, Cambridge University Press. A text on random fields, elliptic PDEs with random coefficients, stochastic Galerkin and Monte Carlo finite element methods, and the numerical solution of stochastic evolution equations, with MATLAB code.
- [Uncertainty Quantification: Theory, Implementation, and Applications](https://doi.org/10.1137/1.9781611973228) - Ralph C. Smith, 2014, book, Society for Industrial and Applied Mathematics. An applied text on parameter estimation, sensitivity analysis, surrogate models and uncertainty propagation, with worked examples from physical and biological models.

## Chapters in the plan

1 Sources of uncertainty; 2 Random fields and the Karhunen-Loève expansion; 3 Elliptic PDEs with random coefficients; 4 Multilevel Monte Carlo; 5 Quasi-Monte Carlo for PDEs; 6 Polynomial chaos and stochastic Galerkin methods; 7 Sparse approximation and holomorphy in infinite dimension; 8 Gaussian process surrogates; 9 Bayesian inverse problems; 10 Well-posedness of the posterior; 11 MCMC in function space: the pCN method; 12 Data assimilation and the ensemble Kalman filter.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [An Introduction to Computational Stochastic PDEs](https://doi.org/10.1017/CBO9781139017329) - Gabriel J. Lord, Catherine E. Powell and others, 2014, book, Cambridge University Press. A text on random fields, elliptic PDEs with random coefficients, stochastic Galerkin and Monte Carlo finite element methods, and the numerical solution of stochastic evolution equations, with MATLAB code.
- [Uncertainty Quantification: Theory, Implementation, and Applications](https://doi.org/10.1137/1.9781611973228) - Ralph C. Smith, 2014, book, Society for Industrial and Applied Mathematics. An applied text on parameter estimation, sensitivity analysis, surrogate models and uncertainty propagation, with worked examples from physical and biological models.
- [Introduction to Uncertainty Quantification](https://doi.org/10.1007/978-3-319-23395-6) - T. J. Sullivan, 2015, book, Springer. A graduate text that covers Bayesian inverse problems, filtering, orthogonal polynomials and polynomial chaos, sensitivity analysis, Monte Carlo and quadrature, and distributional uncertainty.
- [Inverse problems: A Bayesian perspective](https://doi.org/10.1017/S0962492910000061) - A. M. Stuart, 2010, article, Acta Numerica. Sets Bayesian inverse problems in function space and proves that the posterior is well posed and Lipschitz in the data in the Hellinger metric, the milestone of the volume.

## Sources in the plan

Sullivan, *Introduction to Uncertainty Quantification* (2015); Stuart, "Inverse problems: a Bayesian perspective" (*Acta Numerica*, 2010); Smith, *Uncertainty Quantification: Theory, Implementation, and Applications* (2014); Lord, Powell and Shardlow, *An Introduction to Computational Stochastic PDEs* (2014).

### Recent research in the plan

Stuart (2010) set Bayesian inverse problems in function space. Cliffe, Giles, Scheichl and Teckentrup (2011) applied multilevel Monte Carlo to elliptic PDEs with random coefficients. Kuo, Schwab and Sloan (2012) proved dimension-free quasi-Monte Carlo rates. Cohen, DeVore and Schwab (2010) proved best n-term rates for parametric PDEs. Cotter, Roberts, Stuart and White (2013) gave the pCN sampler, whose rate does not degrade with the mesh. Iglesias, Law and Stuart (2013) introduced ensemble Kalman inversion. Liu and Wang (2016) introduced Stein variational gradient descent, and transport maps give a further route to sampling posteriors.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/Distributions/Gaussian`, `Mathlib/Probability/Kernel/Posterior.lean`; little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
