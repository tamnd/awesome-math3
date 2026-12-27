# C16 Quantum Field Theory

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C16

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [C19 Statistical Mechanics](../volumes/C19-statistical-mechanics.md), [G11 Characteristic Classes](../volumes/G11-characteristic-classes.md), [G12 Lie Groups](../volumes/G12-lie-groups.md).

Read next: [X7 Topological Field Theory](../volumes/X7-topological-field-theory.md), [X15 Vertex Algebras and Moonshine](../volumes/X15-vertex-algebras-and-moonshine.md).

## Why read it

Quantum field theory is the most accurate theory in physics, yet in four dimensions no interacting theory has been built with full mathematical rigour. This volume states the axioms, builds the theories that can be built in two and three dimensions, and explains the probabilistic methods that have advanced the subject since 2014.

**Milestone.** The P(φ)_2 models satisfy the Osterwalder-Schrader axioms and so give interacting Wightman theories (Glimm, Jaffe and Spencer).

## Chapters in the plan

1 Classical fields and the action; 2 Free fields and Fock space; 3 The Wightman axioms and reconstruction; 4 Euclidean fields, reflection positivity and the Osterwalder-Schrader theorem; 5 The Gaussian free field and Wick products; 6 Perturbation theory and renormalization; 7 The renormalization group of Wilson and Polchinski; 8 Constructive φ^4 in two and three dimensions; 9 Stochastic quantization and singular SPDEs; 10 Triviality in four dimensions; 11 Liouville theory and the conformal bootstrap; 12 Lattice gauge theory and the mass gap problem.

## Sources in the plan

Glimm and Jaffe, *Quantum Physics: A Functional Integral Point of View* (2nd edition, 1987); Streater and Wightman, *PCT, Spin and Statistics, and All That* (1964); Talagrand, *What Is a Quantum Field Theory?* (2022); Folland, *Quantum Field Theory: A Tourist Guide for Mathematicians* (2008).

### Recent research in the plan

Hairer (2014) built regularity structures, and Gubinelli, Imkeller and Perkowski (2015) built paracontrolled calculus; Gubinelli and Hofmanová (2021) used them to construct Φ^4_3 by a PDE method. Aizenman and Duminil-Copin (2021) proved that φ^4_4 lattice limits are Gaussian. David, Kupiainen, Rhodes and Vargas (2016) built Liouville theory on the sphere, Kupiainen, Rhodes and Vargas (2020) proved the DOZZ formula, and Guillarmou, Kupiainen, Rhodes and Vargas proved the conformal bootstrap for it. The numerical conformal bootstrap has bounded critical exponents of the three-dimensional Ising model since 2012. Chandra, Chevyrev, Hairer and Shen (2022) built the Langevin dynamics of Yang-Mills in two and three dimensions. Chatterjee started a probabilistic program on lattice gauge theories. Bauerschmidt, Brydges and Slade (2019) gave a rigorous renormalization group, and Bauerschmidt, Bodineau and Dagallier used the Polchinski equation to prove log-Sobolev inequalities. The Yang-Mills existence and mass gap problem is open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Distribution/TemperedDistribution.lean`, `Mathlib/Probability/Distributions/Gaussian`; little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
