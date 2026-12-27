# C14 Quantum Mechanics

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C14-quantum-mechanics.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C14

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [N12 Spectral Theory](../volumes/N12-spectral-theory.md), [A9 Lie Algebras](../volumes/A9-lie-algebras.md), [C8 Classical Mechanics](../volumes/C8-classical-mechanics.md).

Read next: [C19 Statistical Mechanics](../volumes/C19-statistical-mechanics.md), [C38 Quantum Computation](../volumes/C38-quantum-computation.md).

## Why read it

Quantum mechanics is the theory of atoms, and its mathematics is the spectral theory of self-adjoint operators and the representations of Lie algebras. This volume states the axioms, solves the standard systems exactly and proves the theorems that make atoms stable.

**Milestone.** Kato's theorem that atomic Hamiltonians are self-adjoint, and the HVZ theorem on their essential spectrum.

## Start here

The books that most chapters of this volume cite.

- [Quantum Mechanics for Mathematicians](https://doi.org/10.1090/gsm/095) - Leon A. Takhtajan, 2008, book, American Mathematical Society. A graduate text that goes from classical mechanics to the axioms of quantum mechanics, the harmonic oscillator, the hydrogen atom and the path integral formulation.

## Chapters in the plan

1 States, observables and measurement; 2 Self-adjoint operators and Stone's theorem; 3 The Schrödinger equation and free motion; 4 The harmonic oscillator; 5 Angular momentum and su(2); 6 The hydrogen atom; 7 Spin and identical particles; 8 Perturbation theory; 9 Scattering theory; 10 Fock space and the Pauli principle; 11 Atoms: Kato's theorem and the HVZ theorem; 12 The semiclassical limit.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Quantum Mechanics for Mathematicians](https://doi.org/10.1090/gsm/095) - Leon A. Takhtajan, 2008, book, American Mathematical Society. A graduate text that goes from classical mechanics to the axioms of quantum mechanics, the harmonic oscillator, the hydrogen atom and the path integral formulation.
- [Spectral gaps without the pressure condition](https://doi.org/10.4007/annals.2018.187.3.5) - Jean Bourgain and Semyon Dyatlov, 2018, article (free), Annals of Mathematics. The paper that proves the fractal uncertainty principle for limit sets of Fuchsian groups and uses it to get a spectral gap for convex co-compact hyperbolic surfaces.
- [Semiclassical measures on hyperbolic surfaces have full support](https://doi.org/10.4310/ACTA.2018.v220.n2.a3) - Semyon Dyatlov and Long Jin, 2018, article (free), Acta Mathematica. The paper that uses the fractal uncertainty principle to prove that every semiclassical limit of Laplace eigenfunctions on a compact hyperbolic surface charges every open set.
- [Mass equidistribution for Hecke eigenforms](https://doi.org/10.4007/annals.2010.172.1517) - Roman Holowinsky and Kannan Soundararajan, 2010, article, Annals of Mathematics. Proves quantum unique ergodicity for holomorphic Hecke eigenforms by two methods that cover each other's failures.
- [Undecidability of the spectral gap](https://doi.org/10.1038/nature16059) - Toby S. Cubitt, David Perez-Garcia and others, 2015, article, Nature. The paper that proves that no algorithm decides whether a translation-invariant quantum spin Hamiltonian on a two-dimensional lattice is gapped or gapless.

## Sources in the plan

Hall, *Quantum Theory for Mathematicians* (2013); Teschl, *Mathematical Methods in Quantum Mechanics* (2nd edition, 2014); Takhtajan, *Quantum Mechanics for Mathematicians* (2008).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Semyon Dyatlov** - Volumes: [N12](../volumes/N12-spectral-theory.md), [C14](../volumes/C14-quantum-mechanics.md). Cited works: 3.

### Recent research in the plan

Frank, Hundertmark, Jex and Nam (2021) improved the constant in the Lieb-Thirring inequality. Bourgain and Dyatlov (2018) proved a fractal uncertainty principle, and Dyatlov and Jin (2018) used it to prove that semiclassical measures on hyperbolic surfaces have full support. Holowinsky and Soundararajan (2010) proved quantum unique ergodicity for holomorphic Hecke eigenforms. Cubitt, Perez-Garcia and Wolf (2015) proved that the spectral gap problem is undecidable. As of December 2026 no refereed proof is known of the ionization conjecture, or of extended states for the Anderson model in three dimensions. Preprints of OpenAI of September 2026 claim both.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/InnerProductSpace/Adjoint.lean`, `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, `Mathlib/Analysis/Fourier/FourierTransform.lean`, `Mathlib/Analysis/Distribution/SchwartzSpace`; little support for unbounded operators in physics.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
