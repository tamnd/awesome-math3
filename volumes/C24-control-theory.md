# C24 Control Theory

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C24

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [N10 Dynamical Systems](../volumes/N10-dynamical-systems.md), [C4 Optimization](../volumes/C4-optimization.md), [P4 Stochastic Processes](../volumes/P4-stochastic-processes.md).

Read next: [C37 Reinforcement Learning](../volumes/C37-reinforcement-learning.md).

## Why read it

Control theory asks how to steer a system to a goal and keep it there despite noise. This volume treats linear systems, stability, optimal control, filtering and nonlinear controllability, and ends with the control of PDEs.

**Milestone.** The Pontryagin maximum principle.

## Chapters in the plan

1 Feedback and the control problem; 2 Controllability and the Kalman rank condition; 3 Observability and duality; 4 Stabilization and pole placement; 5 Lyapunov functions and LaSalle's principle; 6 The linear quadratic regulator and the Riccati equation; 7 The Kalman filter and LQG control; 8 The frequency domain and H∞ control; 9 The Pontryagin maximum principle; 10 Dynamic programming, the HJB equation and viscosity solutions; 11 Nonlinear controllability: Lie brackets and the Chow-Rashevskii theorem; 12 Control of the heat and wave equations.

## Sources in the plan

Sontag, *Mathematical Control Theory* (2nd edition, 1998); Zhou, Doyle and Glover, *Robust and Optimal Control* (1996); Coron, *Control and Nonlinearity* (2007); Liberzon, *Calculus of Variations and Optimal Control Theory* (2012).

### Recent research in the plan

Fazel, Ge, Kakade and Mesbahi (2018) proved that policy gradient converges globally for the linear quadratic regulator. Dean, Mania, Matni, Recht and Tu (2020) gave sample complexity bounds for learning LQR. Control barrier functions give safety guarantees for nonlinear systems, and Koopman operator methods turn nonlinear control into linear algebra. Coron's return method proves controllability for nonlinear PDEs where linearization fails.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/ODE`; no Lyapunov theory (`Mathlib/Control` is about functional programming, not control theory).

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
