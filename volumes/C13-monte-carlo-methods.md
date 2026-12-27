# C13 Monte Carlo Methods

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C13-monte-carlo-methods.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C13

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [P4 Stochastic Processes](../volumes/P4-stochastic-processes.md), [C1 Numerical Analysis](../volumes/C1-numerical-analysis.md).

Read next: [C27 Uncertainty Quantification](../volumes/C27-uncertainty-quantification.md).

## Why read it

Integrals in high dimension and samples from complex distributions are computed with randomness. This volume teaches Monte Carlo and Markov chain Monte Carlo methods and the probability that proves how fast they converge.

**Milestone.** Geometric ergodicity of the Metropolis-Hastings chain under a drift and a minorization condition, and the central limit theorem for Markov chain averages.

## Start here

The books that most chapters of this volume cite.

- [Log-Concave Sampling](https://chewisinho.github.io/main.pdf) - Sinho Chewi, 2026, book (free). A free book draft on the complexity of sampling from log-concave distributions, with non-asymptotic bounds for Langevin and other Markov chain Monte Carlo methods.

## Chapters in the plan

1 Monte Carlo integration and the central limit theorem; 2 Generating random variables; 3 Variance reduction; 4 Importance sampling; 5 Quasi-Monte Carlo and discrepancy; 6 Markov chains on general state spaces; 7 Metropolis-Hastings and Gibbs sampling; 8 Convergence: drift, minorization and coupling; 9 Langevin and Hamiltonian Monte Carlo; 10 Sequential Monte Carlo; 11 Multilevel Monte Carlo.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Log-Concave Sampling](https://chewisinho.github.io/main.pdf) - Sinho Chewi, 2026, book (free). A free book draft on the complexity of sampling from log-concave distributions, with non-asymptotic bounds for Langevin and other Markov chain Monte Carlo methods.
- [The No-U-Turn Sampler: Adaptively Setting Path Lengths in Hamiltonian Monte Carlo](https://jmlr.org/papers/v15/hoffman14a.html) - Matthew D. Hoffman and Andrew Gelman, 2014, article (free), Journal of Machine Learning Research. The paper that introduces the no-U-turn sampler, a Hamiltonian Monte Carlo method that chooses its path length by itself.
- [Theoretical guarantees for approximate sampling from smooth and log-concave densities](https://doi.org/10.1111/rssb.12183) - Arnak S. Dalalyan, 2017, article (free), Journal of the Royal Statistical Society Series B: Statistical Methodology. The paper that gives non-asymptotic bounds in total variation for the unadjusted Langevin algorithm on smooth strongly log-concave targets, with explicit dependence on the dimension.
- [Nonasymptotic convergence analysis for the unadjusted Langevin algorithm](https://doi.org/10.1214/16-AAP1238) - Alain Durmus and Éric Moulines, 2017, article (free), The Annals of Applied Probability. The paper that bounds the distance between the unadjusted Langevin algorithm and its target in total variation, for constant and decreasing step sizes.
- [The Zig-Zag process and super-efficient sampling for Bayesian analysis of big data](https://doi.org/10.1214/18-AOS1715) - Joris Bierkens, Paul Fearnhead and others, 2019, article (free), The Annals of Statistics. The paper that introduces the zig-zag sampler, a non-reversible piecewise deterministic Markov process, and shows that subsampling makes its cost per sample independent of the data size.
- [Rapid Convergence of the Unadjusted Langevin Algorithm: Isoperimetry Suffices](https://arxiv.org/abs/1903.08568) - Santosh S. Vempala and Andre Wibisono, 2019, preprint (free). The paper that proves convergence of the unadjusted Langevin algorithm in KL and Rényi divergence under a log-Sobolev inequality, without log-concavity of the target.

## Sources in the plan

Robert and Casella, *Monte Carlo Statistical Methods* (2nd edition, 2004); Owen, *Monte Carlo Theory, Methods and Examples* (2013); Levin and Peres, *Markov Chains and Mixing Times* (2nd edition, 2017); Chewi, *Log-Concave Sampling* (draft).

### Recent research in the plan

Dalalyan (2017), Durmus and Moulines (2017) and Vempala and Wibisono (2019) gave non-asymptotic bounds for Langevin sampling. Hoffman and Gelman (2014) introduced the no-U-turn sampler. Bierkens, Fearnhead and Roberts (2019) introduced the zig-zag sampler, and Bouchard-Côté, Vollmer and Doucet (2018) the bouncy particle sampler. Kuo, Schwab and Sloan (2012) proved dimension-free rates for quasi-Monte Carlo on PDEs with random coefficients. The proximal sampler of Lee, Shen and Tian (2021) gave sharp rates for log-concave sampling.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/StrongLaw.lean`, `Mathlib/Probability/CentralLimitTheorem.lean`, `Mathlib/Probability/Kernel` (`Invariance.lean`, `Irreducible.lean`), `Mathlib/Probability/Martingale`; no MCMC convergence theory.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
