# P18 Distribution-Free Inference

This page in Vietnamese: [Tiếng Việt](../vi/volumes/P18-distribution-free-inference.md).

[Awesome Math 3.0](../README.md) / [Probability and statistics](../shelves/P-probability-and-statistics.md) / P18

Research. Status: planned. Size: 350 pages.

## Before and after

Read first: [P7 Mathematical Statistics](../volumes/P7-mathematical-statistics.md).

## Why read it

A prediction from a neural network comes with no error bar. Conformal prediction adds one that is valid in finite samples under exchangeability only, whatever the model. This volume teaches that method, its relatives for variable selection (knockoffs), and the new theory of e-values and test martingales, which gives inference that stays valid when you look at the data as it arrives.

**Milestone.** Anytime-valid inference: Ville's inequality for test supermartingales, and universal inference (Wasserman, Ramdas and Balakrishnan, 2020), which gives valid tests and confidence sets in any model with a likelihood.

## Start here

The books that most chapters of this volume cite.

- [Algorithmic Learning in a Random World](https://doi.org/10.1007/978-3-031-06649-8) - Vladimir Vovk, Alexander Gammerman and others, 2022, book, Springer. A book on conformal prediction, with validity under exchangeability, conformal predictive distributions, Venn predictors and online testing of exchangeability.

## Chapters in the plan

1 Exchangeability; 2 Permutation tests revisited; 3 Conformal prediction: full and split; 4 Conditional coverage and why it cannot be had for free; 5 The jackknife+ and cross-conformal methods; 6 Conformal prediction under distribution shift; 7 The false discovery rate and knockoffs; 8 Model-X knockoffs; 9 E-values; 10 Test martingales and Ville's inequality; 11 Anytime-valid inference and universal inference.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Algorithmic Learning in a Random World](https://doi.org/10.1007/978-3-031-06649-8) - Vladimir Vovk, Alexander Gammerman and others, 2022, book, Springer. A book on conformal prediction, with validity under exchangeability, conformal predictive distributions, Venn predictors and online testing of exchangeability.
- [Controlling the false discovery rate via knockoffs](https://doi.org/10.1214/15-AOS1337) - Rina Foygel Barber and Emmanuel J. Candès, 2015, article (free), The Annals of Statistics. Introduces the knockoff filter, which selects variables in linear regression with exact false discovery rate control in finite samples.
- [Distribution-Free Predictive Inference for Regression](https://doi.org/10.1080/01621459.2017.1307116) - Jing Lei, Max G'Sell and others, 2018, article (free), Journal of the American Statistical Association. Studies full and split conformal prediction intervals for regression, proves their coverage and length properties and uses them for variable importance.
- [Conformal Prediction: A Gentle Introduction](https://doi.org/10.1561/2200000101) - Anastasios N. Angelopoulos and Stephen Bates, 2023, article (free), Foundations and Trends in Machine Learning. A hands-on introduction to split conformal prediction and conformal risk control, with worked examples and code for classification and regression.
- [Game-Theoretic Statistics and Safe Anytime-Valid Inference](https://doi.org/10.1214/23-STS894) - Aaditya Ramdas, Peter Grünwald and others, 2023, article (free), Statistical Science. A survey of e-values, test martingales and confidence sequences, which give tests and intervals that stay valid when you stop sampling at any time.

## Sources in the plan

Vovk, Gammerman and Shafer, Algorithmic Learning in a Random World (2nd ed., 2022); Angelopoulos and Bates, Conformal prediction: a gentle introduction (Found. Trends Mach. Learn., 2023); Ramdas, Grünwald, Vovk and Shafer, Game-theoretic statistics and safe anytime-valid inference (Statist. Sci., 2023).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Glenn Shafer** - Volumes: [P18](../volumes/P18-distribution-free-inference.md). Cited works: 2.
- **Vladimir Vovk** - Volumes: [P18](../volumes/P18-distribution-free-inference.md). Cited works: 2.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Conformal Prediction: A Gentle Introduction](https://doi.org/10.1561/2200000101) - Anastasios N. Angelopoulos and Stephen Bates, 2023, article (free), Foundations and Trends in Machine Learning. A hands-on introduction to split conformal prediction and conformal risk control, with worked examples and code for classification and regression.
- [Game-Theoretic Statistics and Safe Anytime-Valid Inference](https://doi.org/10.1214/23-STS894) - Aaditya Ramdas, Peter Grünwald and others, 2023, article (free), Statistical Science. A survey of e-values, test martingales and confidence sequences, which give tests and intervals that stay valid when you stop sampling at any time.

### Recent research in the plan

Lei, G'Sell, Rinaldo, Tibshirani and Wasserman (2018) set out split conformal prediction for regression, and Barber, Candès, Ramdas and Tibshirani (2021) introduced the jackknife+. Barber and Candès (2015) introduced knockoffs, and Candès, Fan, Janson and Lv (2018) model-X knockoffs. Vovk and Wang (2021) set out the theory of e-values, and Wang and Ramdas (2022) the e-BH procedure. Ramdas, Grünwald, Vovk and Shafer (2023) surveyed game-theoretic statistics and safe anytime-valid inference.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/Martingale`; conformal prediction has little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
