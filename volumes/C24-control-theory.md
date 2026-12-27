# C24 Control Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C24-control-theory.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C24

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [N10 Dynamical Systems](../volumes/N10-dynamical-systems.md), [C4 Optimization](../volumes/C4-optimization.md), [P4 Stochastic Processes](../volumes/P4-stochastic-processes.md).

Read next: [C37 Reinforcement Learning](../volumes/C37-reinforcement-learning.md).

## Why read it

Control theory asks how to steer a system to a goal and keep it there despite noise. This volume treats linear systems, stability, optimal control, filtering and nonlinear controllability, and ends with the control of PDEs.

**Milestone.** The Pontryagin maximum principle.

## Start here

The books that most chapters of this volume cite.

- [Calculus of Variations and Optimal Control Theory: A Concise Introduction](https://liberzon.csl.illinois.edu/publications.html) - Daniel Liberzon, 2012, book (free), Princeton University Press. [doi](https://doi.org/10.1515/9781400842643). A first graduate course that goes from the calculus of variations to a full proof of the Pontryagin maximum principle, then dynamic programming and linear quadratic control; the author gives a free preliminary copy.
- [Mathematical Control Theory: Deterministic Finite Dimensional Systems](https://www.sontaglab.org/FTPDIR/sontag_mathematical_control_theory_springer98.pdf) - Eduardo D. Sontag, 1998, book (free), Springer. [doi](https://doi.org/10.1007/978-1-4612-0577-7). A rigorous text on controllability, observability, feedback stabilization, linear quadratic control and time-optimal control, for linear and nonlinear systems; the author offers the full text free.
- [Control and Nonlinearity](https://doi.org/10.1090/surv/136) - Jean-Michel Coron, 2007, book, American Mathematical Society. A monograph on the controllability and stabilization of nonlinear systems in finite and infinite dimension, including the return method for nonlinear PDEs where the linearization is not controllable.
- **Robust and Optimal Control** - Kemin Zhou, John C. Doyle and others, 1996, book, Prentice Hall. A book on control of uncertain linear systems, with H2 and H-infinity control, Riccati equations, model reduction, the small gain theorem and structured singular values.

## Chapters in the plan

1 Feedback and the control problem; 2 Controllability and the Kalman rank condition; 3 Observability and duality; 4 Stabilization and pole placement; 5 Lyapunov functions and LaSalle's principle; 6 The linear quadratic regulator and the Riccati equation; 7 The Kalman filter and LQG control; 8 The frequency domain and H∞ control; 9 The Pontryagin maximum principle; 10 Dynamic programming, the HJB equation and viscosity solutions; 11 Nonlinear controllability: Lie brackets and the Chow-Rashevskii theorem; 12 Control of the heat and wave equations.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Mathematical Control Theory: Deterministic Finite Dimensional Systems](https://www.sontaglab.org/FTPDIR/sontag_mathematical_control_theory_springer98.pdf) - Eduardo D. Sontag, 1998, book (free), Springer. [doi](https://doi.org/10.1007/978-1-4612-0577-7). A rigorous text on controllability, observability, feedback stabilization, linear quadratic control and time-optimal control, for linear and nonlinear systems; the author offers the full text free.
- [Calculus of Variations and Optimal Control Theory: A Concise Introduction](https://liberzon.csl.illinois.edu/publications.html) - Daniel Liberzon, 2012, book (free), Princeton University Press. [doi](https://doi.org/10.1515/9781400842643). A first graduate course that goes from the calculus of variations to a full proof of the Pontryagin maximum principle, then dynamic programming and linear quadratic control; the author gives a free preliminary copy.
- **Robust and Optimal Control** - Kemin Zhou, John C. Doyle and others, 1996, book, Prentice Hall. A book on control of uncertain linear systems, with H2 and H-infinity control, Riccati equations, model reduction, the small gain theorem and structured singular values.
- [Control and Nonlinearity](https://doi.org/10.1090/surv/136) - Jean-Michel Coron, 2007, book, American Mathematical Society. A monograph on the controllability and stabilization of nonlinear systems in finite and infinite dimension, including the return method for nonlinear PDEs where the linearization is not controllable.

## Sources in the plan

Sontag, *Mathematical Control Theory* (2nd edition, 1998); Zhou, Doyle and Glover, *Robust and Optimal Control* (1996); Coron, *Control and Nonlinearity* (2007); Liberzon, *Calculus of Variations and Optimal Control Theory* (2012).

### Recent research in the plan

Fazel, Ge, Kakade and Mesbahi (2018) proved that policy gradient converges globally for the linear quadratic regulator. Dean, Mania, Matni, Recht and Tu (2020) gave sample complexity bounds for learning LQR. Control barrier functions give safety guarantees for nonlinear systems, and Koopman operator methods turn nonlinear control into linear algebra. Coron's return method proves controllability for nonlinear PDEs where linearization fails.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/ODE`; no Lyapunov theory (`Mathlib/Control` is about functional programming, not control theory).

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
