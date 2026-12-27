# P11 Stochastic PDE

This page in Vietnamese: [Tiếng Việt](../vi/volumes/P11-stochastic-pde.md).

[Awesome Math 3.0](../README.md) / [Probability and statistics](../shelves/P-probability-and-statistics.md) / P11

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [P6 Stochastic Calculus](../volumes/P6-stochastic-calculus.md), [N11 Elliptic Equations](../volumes/N11-elliptic-equations.md).

## Why read it

Many models of physics are PDEs driven by noise so rough that their nonlinear terms have no meaning as written. Since 2013 two theories, regularity structures and paracontrolled distributions, give them meaning by renormalization. This volume builds the theory from white noise to the construction of the dynamical Phi^4_3 model.

**Milestone.** The local well-posedness of the dynamical Phi^4_3 model by regularity structures and renormalization (Hairer, 2014), with global existence from Mourrat and Weber (2017).

## Start here

The books that most chapters of this volume cite.

- [A Course on Rough Paths](https://doi.org/10.1007/978-3-030-41556-3) - Peter K. Friz and Martin Hairer, 2020, book, Springer. A course that solves rough differential equations driven by Brownian motion and other rough signals, and then gives a first introduction to regularity structures for singular stochastic PDEs.
- [Stochastic Equations in Infinite Dimensions](https://doi.org/10.1017/cbo9781107295513) - Giuseppe Da Prato and Jerzy Zabczyk, 2014, book, Cambridge University Press. A text on stochastic evolution equations in Hilbert spaces, with Wiener processes, stochastic convolutions, mild solutions, invariant measures and the semigroup method for linear and semilinear equations.

## Chapters in the plan

1 White noise and Gaussian fields; 2 Linear stochastic PDE and mild solutions; 3 The stochastic heat equation; 4 Wick products and Gaussian chaos; 5 Rough paths; 6 Controlled rough paths and rough differential equations; 7 The KPZ equation through the Cole-Hopf transform; 8 Paracontrolled distributions; 9 Regularity structures: models and modelled distributions; 10 Renormalization and the BPHZ theorem; 11 The dynamical Phi^4_3 model.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Stochastic Equations in Infinite Dimensions](https://doi.org/10.1017/cbo9781107295513) - Giuseppe Da Prato and Jerzy Zabczyk, 2014, book, Cambridge University Press. A text on stochastic evolution equations in Hilbert spaces, with Wiener processes, stochastic convolutions, mild solutions, invariant measures and the semigroup method for linear and semilinear equations.
- [A Course on Rough Paths](https://doi.org/10.1007/978-3-030-41556-3) - Peter K. Friz and Martin Hairer, 2020, book, Springer. A course that solves rough differential equations driven by Brownian motion and other rough signals, and then gives a first introduction to regularity structures for singular stochastic PDEs.
- [A theory of regularity structures](https://arxiv.org/abs/1303.5113) - Martin Hairer, 2014, article (free), Inventiones mathematicae. [doi](https://doi.org/10.1007/s00222-014-0505-4). The paper that gives a solution theory for singular stochastic PDEs such as the KPZ equation and the dynamical Phi4 model in three dimensions, with renormalisation done by a structure of local expansions.

## Sources in the plan

Friz and Hairer, A Course on Rough Paths (2nd ed., 2020); Da Prato and Zabczyk, Stochastic Equations in Infinite Dimensions (2nd ed., 2014); Hairer, A theory of regularity structures (Invent. Math., 2014).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Martin Hairer** - Volumes: [P11](../volumes/P11-stochastic-pde.md), [C16](../volumes/C16-quantum-field-theory.md), [C35](../volumes/C35-model-uncertainty-and-rough-volatility.md). Cited works: 2.

### Recent research in the plan

Hairer (2013) solved the KPZ equation by rough paths and built the theory of regularity structures (2014). Gubinelli, Imkeller and Perkowski (2015) introduced paracontrolled distributions. Gubinelli and Perkowski (2018) proved uniqueness of energy solutions of KPZ. Mourrat and Weber (2017) proved that Phi^4_3 comes down from infinity. Bruned, Hairer and Zambotti (2019) built the algebraic renormalization of regularity structures, and Chandra, Chevyrev, Hairer and Shen (2022) built the Langevin dynamics of 2D Yang-Mills theory.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
