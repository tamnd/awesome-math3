# C28 Scientific Machine Learning

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C28

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [C10 Numerical PDE](../volumes/C10-numerical-pde.md), [C12 Mathematics of Machine Learning](../volumes/C12-mathematics-of-machine-learning.md).

## Why read it

Neural networks now solve PDEs, learn solution operators and forecast the weather. This volume states what has been proved about these methods: approximation of functions and operators, error bounds, and the limits that parametric complexity imposes.

**Milestone.** Universal approximation of operators by neural operators (Kovachki et al.) and error estimates for DeepONets (Lanthaler, Mishra and Karniadakis 2022).

## Chapters in the plan

1 The operator learning problem; 2 Neural network approximation in Sobolev spaces; 3 Physics-informed neural networks; 4 The deep Ritz method; 5 Deep BSDE methods for high-dimensional PDEs; 6 Universal approximation of operators: Chen and Chen; 7 DeepONets; 8 Fourier neural operators and neural operators; 9 Approximation rates and parametric complexity; 10 Sample complexity of operator learning; 11 Hybrid solvers; 12 Learned weather prediction.

## Sources in the plan

Kovachki, Li, Liu, Azizzadenesheli, Bhattacharya, Stuart and Anandkumar, "Neural operator: learning maps between function spaces" (*JMLR*, 2023); Kovachki, Lanthaler and Stuart, "Operator learning: algorithms and analysis" (2024); Beck, Hutzenthaler, Jentzen and Kuckuck, "An overview on machine learning methods for partial differential equations" (2023).

### Recent research in the plan

Chen and Chen (1995) proved universal approximation of operators. Raissi, Perdikaris and Karniadakis (2019) introduced physics-informed neural networks. E and Yu (2018) introduced the deep Ritz method, and Han, Jentzen and E (2018) solved high-dimensional PDEs by deep learning. Lu, Jin, Pang, Zhang and Karniadakis (2021) introduced DeepONets, and Li et al. (2021) Fourier neural operators. Kovachki et al. (2023) gave the general theory of neural operators. Lanthaler, Mishra and Karniadakis (2022) proved error bounds for DeepONets, and Lanthaler and Stuart proved a curse of parametric complexity. Grohs, Hornung, Jentzen and von Wurstemberger proved that networks overcome the curse of dimensionality for Black-Scholes PDEs. Lam et al. (2023) built GraphCast for medium-range weather.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
