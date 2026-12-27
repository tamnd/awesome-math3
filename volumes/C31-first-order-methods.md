# C31 First-Order Methods

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C31

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [C17 Convex Analysis](../volumes/C17-convex-analysis.md), [P3 Probability Theory](../volumes/P3-probability-theory.md).

## Why read it

Large problems in learning and imaging are solved with gradients only. This volume proves the best rates that gradient methods can reach, shows how computers now find and verify these rates, and treats the stochastic and nonconvex problems of machine learning.

**Milestone.** The rate O(L/k^2) is optimal for smooth convex minimization with first-order methods, and the optimized gradient method of Kim and Fessler reaches the exact lower bound.

## Chapters in the plan

1 The oracle model; 2 Gradient descent; 3 Lower bounds; 4 Acceleration and the optimized gradient method; 5 Performance estimation problems; 6 Proximal methods and operator splitting; 7 Mirror descent; 8 Stochastic gradient descent and variance reduction; 9 Adaptive methods; 10 Stationary points of nonconvex functions; 11 Escaping saddles and the Kurdyka-Łojasiewicz property; 12 Step sizes beyond 1/L.

## Sources in the plan

Nesterov, *Lectures on Convex Optimization* (2018); Beck, *First-Order Methods in Optimization* (2017); Lan, *First-order and Stochastic Optimization Methods for Machine Learning* (2020); d'Aspremont, Scieur and Taylor, *Acceleration Methods* (2021).

### Recent research in the plan

Drori and Teboulle (2014) introduced performance estimation, and Taylor, Hendrickx and Glineur (2017) made it exact. Kim and Fessler (2016) found the optimized gradient method. Altschuler and Parrilo (2023) and Grimmer (2023) proved that long step sizes speed up gradient descent. Carmon, Duchi, Hinder and Sidford (2020) proved lower bounds for finding stationary points. Lee, Simchowitz, Jordan and Recht (2016) proved that gradient descent avoids strict saddles, and Jin, Ge, Netrapalli, Kakade and Jordan (2017) escaped them in polynomial time. Attouch, Bolte and Svaiter (2013) and Bolte, Sabach and Teboulle (2014) proved convergence under the Kurdyka-Łojasiewicz property. Reddi, Kale and Kumar (2018) proved that Adam can fail to converge. Variance reduction (SAG, SVRG, SAGA) and Katyusha (Allen-Zhu 2017) gave optimal finite-sum rates. Bauschke, Bolte and Teboulle (2017) and Lu, Freund and Nesterov (2018) introduced relative smoothness. Su, Boyd and Candès (2016) gave the ODE limit of acceleration.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Convex`, `Mathlib/Analysis/Calculus/Gradient`; little support for algorithms.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
