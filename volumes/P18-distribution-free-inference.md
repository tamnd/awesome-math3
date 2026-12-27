# P18 Distribution-Free Inference

[Awesome Math 3.0](../README.md) / [Probability and statistics](../shelves/P-probability-and-statistics.md) / P18

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [P7 Mathematical Statistics](../volumes/P7-mathematical-statistics.md).

## Why read it

A prediction from a neural network comes with no error bar. Conformal prediction adds one that is valid in finite samples under exchangeability only, whatever the model. This volume teaches that method, its relatives for variable selection (knockoffs), and the new theory of e-values and test martingales, which gives inference that stays valid when you look at the data as it arrives.

**Milestone.** Anytime-valid inference: Ville's inequality for test supermartingales, and universal inference (Wasserman, Ramdas and Balakrishnan, 2020), which gives valid tests and confidence sets in any model with a likelihood.

## Chapters in the plan

1 Exchangeability; 2 Permutation tests revisited; 3 Conformal prediction: full and split; 4 Conditional coverage and why it cannot be had for free; 5 The jackknife+ and cross-conformal methods; 6 Conformal prediction under distribution shift; 7 The false discovery rate and knockoffs; 8 Model-X knockoffs; 9 E-values; 10 Test martingales and Ville's inequality; 11 Anytime-valid inference and universal inference.

## Sources in the plan

Vovk, Gammerman and Shafer, Algorithmic Learning in a Random World (2nd ed., 2022); Angelopoulos and Bates, Conformal prediction: a gentle introduction (Found. Trends Mach. Learn., 2023); Ramdas, Grünwald, Vovk and Shafer, Game-theoretic statistics and safe anytime-valid inference (Statist. Sci., 2023).

### Recent research in the plan

Lei, G'Sell, Rinaldo, Tibshirani and Wasserman (2018) set out split conformal prediction for regression, and Barber, Candès, Ramdas and Tibshirani (2021) introduced the jackknife+. Barber and Candès (2015) introduced knockoffs, and Candès, Fan, Janson and Lv (2018) model-X knockoffs. Vovk and Wang (2021) set out the theory of e-values, and Wang and Ramdas (2022) the e-BH procedure. Ramdas, Grünwald, Vovk and Shafer (2023) surveyed game-theoretic statistics and safe anytime-valid inference.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/Martingale`; conformal prediction has little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
