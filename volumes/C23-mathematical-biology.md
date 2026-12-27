# C23 Mathematical Biology

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C23-mathematical-biology.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C23

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [N9 Partial Differential Equations](../volumes/N9-partial-differential-equations.md), [N10 Dynamical Systems](../volumes/N10-dynamical-systems.md), [P4 Stochastic Processes](../volumes/P4-stochastic-processes.md).

Read next: [C36 Mathematics of Evolution](../volumes/C36-mathematics-of-evolution.md).

## Why read it

Populations grow, epidemics spread, nerves fire and patterns form, and each of these processes has a model with mathematics of its own. This volume treats ODE, stochastic and PDE models of populations, epidemics, genetics, neurons and morphogenesis, and proves the main theorems about them.

**Milestone.** The minimal speed 2√(rD) of travelling fronts for the Fisher-KPP equation (Kolmogorov, Petrovsky and Piskunov 1937), and the spreading speed of Aronson and Weinberger.

## Start here

The books that most chapters of this volume cite.

- [Parabolic Equations in Biology: Growth, Reaction, Movement and Diffusion](https://doi.org/10.1007/978-3-319-19500-1) - Benoît Perthame, 2015, book, Springer. A short course on reaction-diffusion equations from biology, with travelling waves, Turing instability, the Keller-Segel system and its blow-up, and entropy methods.
- [Mathematical Tools for Understanding Infectious Disease Dynamics](https://doi.org/10.1515/9781400845620) - Odo Diekmann, Hans Heesterbeek and others, 2013, book, Princeton University Press. A text on epidemic models that defines the basic reproduction number through the next-generation operator and treats stochastic and deterministic SIR models, heterogeneity and inference from data, with exercises and solutions.
- [Mathematical Physiology I: Cellular Physiology](https://doi.org/10.1007/978-0-387-75847-3) - James Keener and James Sneyd, 2009, book, Springer. The first volume of a text on physiology models, with membrane transport, excitable cells and the Hodgkin-Huxley equations, calcium dynamics and cellular signalling.
- [Mathematical Physiology II: Systems Physiology](https://doi.org/10.1007/978-0-387-79388-7) - James Keener and James Sneyd, 2009, book, Springer. The second volume of a text on physiology models, with the heart, blood and circulation, respiration, muscle, hormones, the kidney and the retina.
- [Mathematical Biology II: Spatial Models and Biomedical Applications](https://doi.org/10.1007/b98869) - J. D. Murray, 2003, book, Springer. The second volume, on spatial models such as Turing patterns, chemotaxis, animal coat markings, spread of epidemics and wound healing.

## Chapters in the plan

1 Growth of a single population; 2 Lotka-Volterra and competition; 3 Structured populations: Leslie matrices, Perron-Frobenius and the renewal equation; 4 The SIR model, R_0 and the final size; 5 Stochastic epidemics and branching processes; 6 Epidemics on networks; 7 Population genetics: selection, drift and mutation; 8 Neurons: Hodgkin-Huxley and FitzHugh-Nagumo; 9 Diffusion of populations; 10 Turing patterns; 11 Chemotaxis and the Keller-Segel system; 12 Travelling waves and spreading speed.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Mathematical Biology I: An Introduction](https://doi.org/10.1007/b98868) - J. D. Murray, 2002, book, Springer. The first volume, with population dynamics, reaction kinetics, oscillators, epidemic models and travelling waves for the Fisher-KPP equation.
- [Mathematical Biology II: Spatial Models and Biomedical Applications](https://doi.org/10.1007/b98869) - J. D. Murray, 2003, book, Springer. The second volume, on spatial models such as Turing patterns, chemotaxis, animal coat markings, spread of epidemics and wound healing.
- [Mathematical Physiology I: Cellular Physiology](https://doi.org/10.1007/978-0-387-75847-3) - James Keener and James Sneyd, 2009, book, Springer. The first volume of a text on physiology models, with membrane transport, excitable cells and the Hodgkin-Huxley equations, calcium dynamics and cellular signalling.
- [Mathematical Physiology II: Systems Physiology](https://doi.org/10.1007/978-0-387-79388-7) - James Keener and James Sneyd, 2009, book, Springer. The second volume of a text on physiology models, with the heart, blood and circulation, respiration, muscle, hormones, the kidney and the retina.
- [Mathematical Tools for Understanding Infectious Disease Dynamics](https://doi.org/10.1515/9781400845620) - Odo Diekmann, Hans Heesterbeek and others, 2013, book, Princeton University Press. A text on epidemic models that defines the basic reproduction number through the next-generation operator and treats stochastic and deterministic SIR models, heterogeneity and inference from data, with exercises and solutions.
- [Parabolic Equations in Biology: Growth, Reaction, Movement and Diffusion](https://doi.org/10.1007/978-3-319-19500-1) - Benoît Perthame, 2015, book, Springer. A short course on reaction-diffusion equations from biology, with travelling waves, Turing instability, the Keller-Segel system and its blow-up, and entropy methods.

## Sources in the plan

Murray, *Mathematical Biology I and II* (3rd edition, 2002 and 2003); Keener and Sneyd, *Mathematical Physiology* (2nd edition, 2009); Diekmann, Heesterbeek and Britton, *Mathematical Tools for Understanding Infectious Disease Dynamics* (2013); Perthame, *Parabolic Equations in Biology* (2015).

## People

The people whose works this volume cites most, and the people chosen for it.

- **J. D. Murray** - Volumes: [C23](../volumes/C23-mathematical-biology.md). Cited works: 2.
- **James Keener** - Volumes: [C23](../volumes/C23-mathematical-biology.md). Cited works: 2.
- **James Sneyd** - Volumes: [C23](../volumes/C23-mathematical-biology.md). Cited works: 2.

### Recent research in the plan

Britton, Ball and Trapman (2020) showed that population heterogeneity lowers the herd immunity level. Janson, Luczak and Windridge (2014) proved a law of large numbers for SIR epidemics on random graphs. Blanchet, Dolbeault and Perthame (2006) proved the 8π threshold for the Keller-Segel system in two dimensions. Hamel, Nolen, Roquejoffre and Ryzhik (2013) gave a short PDE proof of Bramson's logarithmic delay for Fisher-KPP fronts. Raspopovic, Marcon, Russo and Sharpe (2014) gave evidence that digit patterning follows a Turing mechanism.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/ODE`, `Mathlib/LinearAlgebra/Matrix/Irreducible`, `Mathlib/LinearAlgebra/Matrix/Stochastic.lean`; little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
