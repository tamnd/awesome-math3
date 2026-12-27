# C35 Model Uncertainty and Rough Volatility

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C35

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [C22 Mathematical Finance](../volumes/C22-mathematical-finance.md), [N21 Optimal Transport](../volumes/N21-optimal-transport.md).

## Why read it

Classical finance assumes one known model, but markets show that every model is wrong. This volume treats two answers: pricing that holds for every model consistent with observed prices, which leads to martingale optimal transport, and volatility models driven by rough fractional noise, which fit observed data.

**Milestone.** The superhedging duality for martingale optimal transport (Beiglböck, Henry-Labordère and Penkner 2013): the cheapest model-free hedge equals the highest price over all martingale models that fit the market.

## Chapters in the plan

1 Where Black-Scholes fails; 2 The fundamental theorem of asset pricing revisited; 3 Superhedging duality; 4 Quasi-sure analysis; 5 The Bouchard-Nutz theorem; 6 Martingale optimal transport; 7 The left-curtain coupling; 8 Fractional Brownian motion and rough paths; 9 Evidence for rough volatility; 10 The rough Heston model; 11 Pricing and asymptotics under rough volatility; 12 Hedging with learned strategies.

## Sources in the plan

Henry-Labordère, *Model-free Hedging: A Martingale Optimal Transport Viewpoint* (2017); Bayer, Friz, Fukasawa, Gatheral, Jacquier and Rosenbaum (editors), *Rough Volatility* (SIAM, 2023); Friz and Hairer, *A Course on Rough Paths* (2nd edition, 2020).

### Recent research in the plan

Gatheral, Jaisson and Rosenbaum (2018) proposed rough volatility. El Euch and Rosenbaum (2019) found the characteristic function of the rough Heston model. Bayer, Friz and Gatheral (2016) priced options under rough volatility. Beiglböck, Henry-Labordère and Penkner (2013) proved the martingale transport duality, and Beiglböck and Juillet (2016) found the left-curtain coupling. Dolinsky and Soner (2014) proved the duality in continuous time. Bouchard and Nutz (2015) proved the fundamental theorem under model uncertainty, and Burzoni, Frittelli, Hou, Maggis and Obłój extended it pathwise. Buehler, Gonon, Teichmann and Wood (2019) introduced deep hedging. Whether volatility is rough is still debated in the statistical literature.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/Martingale`; little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
