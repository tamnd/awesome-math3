# C14 Quantum Mechanics

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C14

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [N12 Spectral Theory](../volumes/N12-spectral-theory.md), [A9 Lie Algebras](../volumes/A9-lie-algebras.md), [C8 Classical Mechanics](../volumes/C8-classical-mechanics.md).

Read next: [C19 Statistical Mechanics](../volumes/C19-statistical-mechanics.md), [C38 Quantum Computation](../volumes/C38-quantum-computation.md).

## Why read it

Quantum mechanics is the theory of atoms, and its mathematics is the spectral theory of self-adjoint operators and the representations of Lie algebras. This volume states the axioms, solves the standard systems exactly and proves the theorems that make atoms stable.

**Milestone.** Kato's theorem that atomic Hamiltonians are self-adjoint, and the HVZ theorem on their essential spectrum.

## Chapters in the plan

1 States, observables and measurement; 2 Self-adjoint operators and Stone's theorem; 3 The Schrödinger equation and free motion; 4 The harmonic oscillator; 5 Angular momentum and su(2); 6 The hydrogen atom; 7 Spin and identical particles; 8 Perturbation theory; 9 Scattering theory; 10 Fock space and the Pauli principle; 11 Atoms: Kato's theorem and the HVZ theorem; 12 The semiclassical limit.

## Sources in the plan

Hall, *Quantum Theory for Mathematicians* (2013); Teschl, *Mathematical Methods in Quantum Mechanics* (2nd edition, 2014); Takhtajan, *Quantum Mechanics for Mathematicians* (2008).

### Recent research in the plan

Frank, Hundertmark, Jex and Nam (2021) improved the constant in the Lieb-Thirring inequality. Bourgain and Dyatlov (2018) proved a fractal uncertainty principle, and Dyatlov and Jin (2018) used it to prove that semiclassical measures on hyperbolic surfaces have full support. Holowinsky and Soundararajan (2010) proved quantum unique ergodicity for holomorphic Hecke eigenforms. Cubitt, Perez-Garcia and Wolf (2015) proved that the spectral gap problem is undecidable. As of December 2026 no refereed proof is known of the ionization conjecture, or of extended states for the Anderson model in three dimensions. Preprints of OpenAI of September 2026 claim both.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, `Mathlib/Analysis/Fourier/FourierTransform.lean`, `Mathlib/Analysis/Distribution/SchwartzSpace`; little support for unbounded operators in physics.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
