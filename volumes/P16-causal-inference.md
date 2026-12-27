# P16 Causal Inference

[Awesome Math 3.0](../README.md) / [Probability and statistics](../shelves/P-probability-and-statistics.md) / P16

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [P7 Mathematical Statistics](../volumes/P7-mathematical-statistics.md).

## Why read it

Correlation does not give causation, but under stated assumptions data can. This volume gives the two languages of causal inference (potential outcomes and causal graphs), the conditions under which an effect can be identified, and the modern estimators that are efficient even when nuisance functions are learned by flexible methods.

**Milestone.** Semiparametric efficiency for the average treatment effect, and double machine learning (Chernozhukov, Chetverikov, Demirer, Duflo, Hansen, Newey and Robins, 2018): with Neyman-orthogonal scores and cross-fitting, the estimator is root-n consistent and efficient.

## Chapters in the plan

1 Potential outcomes; 2 Randomized experiments and Fisher's exact tests; 3 Neyman's design-based inference; 4 Observational studies: ignorability and propensity scores; 5 Causal graphs and structural models; 6 d-separation and the backdoor criterion; 7 The do-calculus and identification; 8 Instrumental variables; 9 Difference in differences and synthetic control; 10 Regression discontinuity; 11 Sensitivity analysis; 12 Semiparametric efficiency, double robustness and double machine learning.

## Sources in the plan

Imbens and Rubin, Causal Inference for Statistics, Social, and Biomedical Sciences (2015); Pearl, Causality (2nd ed., 2009); Hernán and Robins, Causal Inference: What If (2020).

### Recent research in the plan

Chernozhukov and coauthors (2018) introduced double machine learning, and Wager and Athey (2018) built causal forests for heterogeneous effects. Goodman-Bacon (2021) and Callaway and Sant'Anna (2021) showed the problems of two-way fixed effects under staggered adoption and gave estimators that avoid them. Peters, Bühlmann and Meinshausen (2016) introduced invariant causal prediction. VanderWeele and Ding (2017) introduced the E-value for sensitivity analysis. Card, Angrist and Imbens received the 2021 Nobel Memorial Prize in Economic Sciences, the last two for the analysis of causal relationships.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
