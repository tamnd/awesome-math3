# C22 Mathematical Finance

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C22-mathematical-finance.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C22

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [P6 Stochastic Calculus](../volumes/P6-stochastic-calculus.md), [C4 Optimization](../volumes/C4-optimization.md).

Read next: [C35 Model Uncertainty and Rough Volatility](../volumes/C35-model-uncertainty-and-rough-volatility.md).

## Why read it

The price of a financial contract is fixed by the absence of arbitrage, and this principle turns into martingale theory and stochastic calculus. This volume proves the fundamental theorems of asset pricing and derives the main models for options, interest rates and portfolios.

**Milestone.** The Delbaen-Schachermayer theorem: a semimartingale market satisfies no free lunch with vanishing risk if and only if it has an equivalent sigma-martingale measure.

## Start here

The books that most chapters of this volume cite.

- [Stochastic Finance: An Introduction in Discrete Time](https://doi.org/10.1515/9783110463453) - Hans Föllmer and Alexander Schied, 2016, book, De Gruyter. A discrete-time text that proves the fundamental theorem of asset pricing, then treats utility, risk measures, American claims, superhedging and efficient hedging with full proofs.
- [The Mathematics of Arbitrage](https://doi.org/10.1007/978-3-540-31299-4) - Freddy Delbaen and Walter Schachermayer, 2006, book, Springer. A guided tour of arbitrage theory followed by the original papers, including the proof that no free lunch with vanishing risk is equivalent to an equivalent sigma-martingale measure, the milestone of the volume.
- [Stochastic Calculus for Finance II: Continuous-Time Models](https://doi.org/10.1007/978-1-4757-4296-1) - Steven E. Shreve, 2004, book, Springer. A course text that builds Brownian motion, the Ito integral and Girsanov's theorem, then uses them for Black-Scholes pricing, risk-neutral measures, American options, jumps and term-structure models.

## Chapters in the plan

1 One-period markets and arbitrage; 2 Discrete time and the Dalang-Morton-Willinger theorem; 3 The binomial model; 4 Itô calculus for finance; 5 The Black-Scholes model; 6 Change of measure and pricing; 7 American options and optimal stopping; 8 Interest rate models and the HJM framework; 9 Stochastic volatility; 10 Portfolio optimization by duality; 11 Risk measures; 12 The Delbaen-Schachermayer theorem.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Stochastic Calculus for Finance II: Continuous-Time Models](https://doi.org/10.1007/978-1-4757-4296-1) - Steven E. Shreve, 2004, book, Springer. A course text that builds Brownian motion, the Ito integral and Girsanov's theorem, then uses them for Black-Scholes pricing, risk-neutral measures, American options, jumps and term-structure models.
- [The Mathematics of Arbitrage](https://doi.org/10.1007/978-3-540-31299-4) - Freddy Delbaen and Walter Schachermayer, 2006, book, Springer. A guided tour of arbitrage theory followed by the original papers, including the proof that no free lunch with vanishing risk is equivalent to an equivalent sigma-martingale measure, the milestone of the volume.
- [Stochastic Finance: An Introduction in Discrete Time](https://doi.org/10.1515/9783110463453) - Hans Föllmer and Alexander Schied, 2016, book, De Gruyter. A discrete-time text that proves the fundamental theorem of asset pricing, then treats utility, risk measures, American claims, superhedging and efficient hedging with full proofs.
- [Volatility is rough](https://doi.org/10.1080/14697688.2017.1393551) - Jim Gatheral, Thibault Jaisson and others, 2018, article (free), Quantitative Finance. Shows from market data that log-volatility behaves like a fractional Brownian motion with Hurst index near 0.1, and starts the rough volatility models that the volume discusses.

## Sources in the plan

Föllmer and Schied, *Stochastic Finance* (4th edition, 2016); Shreve, *Stochastic Calculus for Finance II* (2004); Delbaen and Schachermayer, *The Mathematics of Arbitrage* (2006).

### Recent research in the plan

Gatheral, Jaisson and Rosenbaum (2018) gave evidence that volatility is rough. Beiglböck, Henry-Labordère and Penkner (2013) and Galichon, Henry-Labordère and Touzi (2014) founded martingale optimal transport for model-independent pricing. Bouchard and Nutz (2015) proved the fundamental theorem under model uncertainty in discrete time. Buehler, Gonon, Teichmann and Wood (2019) introduced deep hedging.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/Martingale`, `Mathlib/Probability/BrownianMotion`, `Mathlib/Probability/Process`; no stochastic integral.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
