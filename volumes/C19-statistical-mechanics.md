# C19 Statistical Mechanics

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C19

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [P3 Probability Theory](../volumes/P3-probability-theory.md), [C14 Quantum Mechanics](../volumes/C14-quantum-mechanics.md).

Read next: [C16 Quantum Field Theory](../volumes/C16-quantum-field-theory.md), [C39 Quantum Many-Body Systems](../volumes/C39-quantum-many-body-systems.md).

## Why read it

Statistical mechanics explains how phase transitions arise from many simple interactions. This volume builds Gibbs measures on lattices, proves that the Ising model has a phase transition, and states the quantum side through KMS states and the free Bose gas.

**Milestone.** The Peierls argument for the phase transition of the Ising model in two dimensions, and the exact critical point of the random-cluster model on ℤ^2 by self-duality (Beffara and Duminil-Copin 2012).

## Chapters in the plan

1 Ensembles and entropy; 2 The thermodynamic limit; 3 Gibbs measures and the DLR equations; 4 The Ising model and the Peierls argument; 5 Correlation inequalities: GKS, FKG and Lee-Yang; 6 Mean field theory and the Curie-Weiss model; 7 The random-cluster representation; 8 Uniqueness: Dobrushin's condition; 9 Continuous symmetry and the Mermin-Wagner theorem; 10 The renormalization group in outline; 11 Quantum statistical mechanics: KMS states and Bose-Einstein condensation of the free gas; 12 Glauber dynamics and mixing.

## Sources in the plan

Friedli and Velenik, *Statistical Mechanics of Lattice Systems* (2017); Ruelle, *Statistical Mechanics: Rigorous Results* (1969); Duminil-Copin, *Lectures on the Ising and Potts Models on the Hypercubic Lattice* (2019).

### Recent research in the plan

Duminil-Copin received the Fields Medal in 2022 for work on phase transitions. Duminil-Copin, Sidoravicius and Tassion (2017) proved that the random-cluster phase transition on ℤ^2 is continuous for q in [1, 4]. Aizenman and Duminil-Copin (2021) proved that the Ising and φ^4 scaling limits are Gaussian in four dimensions. Smirnov (2010) and Chelkak and Smirnov (2012) proved conformal invariance of the critical Ising model. Duminil-Copin, Raoufi and Tassion (2019) proved sharpness of the phase transition by randomized algorithms.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Probability/Kernel`; little support (no Gibbs measures or Ising model).

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
