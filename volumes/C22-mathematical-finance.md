# C22 Mathematical Finance

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C22

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [P6 Stochastic Calculus](../volumes/P6-stochastic-calculus.md), [C4 Optimization](../volumes/C4-optimization.md).

Read next: [C35 Model Uncertainty and Rough Volatility](../volumes/C35-model-uncertainty-and-rough-volatility.md).

## Why read it

The price of a financial contract is fixed by the absence of arbitrage, and this principle turns into martingale theory and stochastic calculus. This volume proves the fundamental theorems of asset pricing and derives the main models for options, interest rates and portfolios.

**Milestone.** The Delbaen-Schachermayer theorem: a semimartingale market satisfies no free lunch with vanishing risk if and only if it has an equivalent sigma-martingale measure.

## Chapters in the plan

1 One-period markets and arbitrage; 2 Discrete time and the Dalang-Morton-Willinger theorem; 3 The binomial model; 4 Itô calculus for finance; 5 The Black-Scholes model; 6 Change of measure and pricing; 7 American options and optimal stopping; 8 Interest rate models and the HJM framework; 9 Stochastic volatility; 10 Portfolio optimization by duality; 11 Risk measures; 12 The Delbaen-Schachermayer theorem.

## Sources in the plan

Föllmer and Schied, *Stochastic Finance* (4th edition, 2016); Shreve, *Stochastic Calculus for Finance II* (2004); Delbaen and Schachermayer, *The Mathematics of Arbitrage* (2006).

### Recent research in the plan

Gatheral, Jaisson and Rosenbaum (2018) gave evidence that volatility is rough. Beiglböck, Henry-Labordère and Penkner (2013) and Galichon, Henry-Labordère and Touzi (2014) founded martingale optimal transport for model-independent pricing. Bouchard and Nutz (2015) proved the fundamental theorem under model uncertainty in discrete time. Buehler, Gonon, Teichmann and Wood (2019) introduced deep hedging.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/Martingale`, `Mathlib/Probability/BrownianMotion`, `Mathlib/Probability/Process`; no stochastic integral.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
