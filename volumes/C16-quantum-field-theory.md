# C16 Quantum Field Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C16-quantum-field-theory.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C16

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [C19 Statistical Mechanics](../volumes/C19-statistical-mechanics.md), [G11 Characteristic Classes](../volumes/G11-characteristic-classes.md), [G12 Lie Groups](../volumes/G12-lie-groups.md).

Read next: [X7 Topological Field Theory](../volumes/X7-topological-field-theory.md), [X15 Vertex Algebras and Moonshine](../volumes/X15-vertex-algebras-and-moonshine.md).

## Why read it

Quantum field theory is the most accurate theory in physics, yet in four dimensions no interacting theory has been built with full mathematical rigour. This volume states the axioms, builds the theories that can be built in two and three dimensions, and explains the probabilistic methods that have advanced the subject since 2014.

**Milestone.** The P(φ)_2 models satisfy the Osterwalder-Schrader axioms and so give interacting Wightman theories (Glimm, Jaffe and Spencer).

## Start here

The books that most chapters of this volume cite.

- [What Is a Quantum Field Theory?](https://doi.org/10.1017/9781108225144) - Michel Talagrand, 2022, book, Cambridge University Press. A first introduction for mathematicians, which builds free fields, Fock space, perturbation theory and renormalization with precise statements and worked computations.
- [Quantum Field Theory: A Tourist Guide for Mathematicians](https://doi.org/10.1090/surv/149) - Gerald B. Folland, 2008, book, American Mathematical Society. A guide for mathematicians to the physics of quantum fields, with free fields, Feynman diagrams, renormalization and gauge theories.
- [PCT, Spin and Statistics, and All That](https://doi.org/10.1515/9781400884230) - Raymond F. Streater and Arthur S. Wightman, 2001, book, Princeton University Press. A short text that states the Wightman axioms, proves the reconstruction theorem and derives the PCT theorem and the connection of spin and statistics.
- [Quantum Physics: A Functional Integral Point of View](https://doi.org/10.1007/978-1-4612-4728-9) - James Glimm and Arthur Jaffe, 1987, book, Springer. The monograph of constructive field theory, with Euclidean fields, the Osterwalder-Schrader axioms, cluster expansions and the construction of the P(φ)_2 models.

## Chapters in the plan

1 Classical fields and the action; 2 Free fields and Fock space; 3 The Wightman axioms and reconstruction; 4 Euclidean fields, reflection positivity and the Osterwalder-Schrader theorem; 5 The Gaussian free field and Wick products; 6 Perturbation theory and renormalization; 7 The renormalization group of Wilson and Polchinski; 8 Constructive φ^4 in two and three dimensions; 9 Stochastic quantization and singular SPDEs; 10 Triviality in four dimensions; 11 Liouville theory and the conformal bootstrap; 12 Lattice gauge theory and the mass gap problem.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Quantum Physics: A Functional Integral Point of View](https://doi.org/10.1007/978-1-4612-4728-9) - James Glimm and Arthur Jaffe, 1987, book, Springer. The monograph of constructive field theory, with Euclidean fields, the Osterwalder-Schrader axioms, cluster expansions and the construction of the P(φ)_2 models.
- [PCT, Spin and Statistics, and All That](https://doi.org/10.1515/9781400884230) - Raymond F. Streater and Arthur S. Wightman, 2001, book, Princeton University Press. A short text that states the Wightman axioms, proves the reconstruction theorem and derives the PCT theorem and the connection of spin and statistics.
- [Quantum Field Theory: A Tourist Guide for Mathematicians](https://doi.org/10.1090/surv/149) - Gerald B. Folland, 2008, book, American Mathematical Society. A guide for mathematicians to the physics of quantum fields, with free fields, Feynman diagrams, renormalization and gauge theories.
- [What Is a Quantum Field Theory?](https://doi.org/10.1017/9781108225144) - Michel Talagrand, 2022, book, Cambridge University Press. A first introduction for mathematicians, which builds free fields, Fock space, perturbation theory and renormalization with precise statements and worked computations.
- [A theory of regularity structures](https://arxiv.org/abs/1303.5113) - Martin Hairer, 2014, article (free), Inventiones mathematicae. [doi](https://doi.org/10.1007/s00222-014-0505-4). The paper that gives a solution theory for singular stochastic PDEs such as the KPZ equation and the dynamical Phi4 model in three dimensions, with renormalisation done by a structure of local expansions.
- [Paracontrolled distributions and singular PDEs](https://doi.org/10.1017/fmp.2015.2) - Massimiliano Gubinelli, Peter Imkeller and others, 2015, article (free), Forum of Mathematics, Pi. The paper that introduces paracontrolled calculus, a method based on paraproducts for singular stochastic PDEs, which later gave a PDE construction of the Φ^4_3 measure.

## Sources in the plan

Glimm and Jaffe, *Quantum Physics: A Functional Integral Point of View* (2nd edition, 1987); Streater and Wightman, *PCT, Spin and Statistics, and All That* (1964); Talagrand, *What Is a Quantum Field Theory?* (2022); Folland, *Quantum Field Theory: A Tourist Guide for Mathematicians* (2008).

### Recent research in the plan

Hairer (2014) built regularity structures, and Gubinelli, Imkeller and Perkowski (2015) built paracontrolled calculus; Gubinelli and Hofmanová (2021) used them to construct Φ^4_3 by a PDE method. Aizenman and Duminil-Copin (2021) proved that φ^4_4 lattice limits are Gaussian. David, Kupiainen, Rhodes and Vargas (2016) built Liouville theory on the sphere, Kupiainen, Rhodes and Vargas (2020) proved the DOZZ formula, and Guillarmou, Kupiainen, Rhodes and Vargas proved the conformal bootstrap for it. The numerical conformal bootstrap has bounded critical exponents of the three-dimensional Ising model since 2012. Chandra, Chevyrev, Hairer and Shen (2022) built the Langevin dynamics of Yang-Mills in two and three dimensions. Chatterjee started a probabilistic program on lattice gauge theories. Bauerschmidt, Brydges and Slade (2019) gave a rigorous renormalization group, and Bauerschmidt, Bodineau and Dagallier used the Polchinski equation to prove log-Sobolev inequalities. The Yang-Mills existence and mass gap problem is open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Distribution/TemperedDistribution.lean`, `Mathlib/Probability/Distributions/Gaussian`; little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
