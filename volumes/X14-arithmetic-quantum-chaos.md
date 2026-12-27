# X14 Arithmetic Quantum Chaos

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X14

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [N48 Quantum Chaos and Scattering Resonances](../volumes/N48-quantum-chaos-scattering-resonances.md), [T11 Automorphic Forms](../volumes/T11-automorphic-forms.md), [X8 Homogeneous Dynamics](../volumes/X8-homogeneous-dynamics.md).

## Why read it

Quantum ergodicity (N48) says that most high-frequency eigenfunctions on a chaotic surface spread out evenly. On arithmetic surfaces the Hecke operators give extra symmetry, and with it one can prove that every eigenfunction does. The proof joins automorphic forms, the measure rigidity of homogeneous dynamics and analytic number theory, and is one of the clearest places to see three shelves work as one.

**Milestone.** Lindenstrauss's arithmetic quantum unique ergodicity (2006): on a compact arithmetic hyperbolic surface, Hecke-Maass eigenforms equidistribute as the eigenvalue grows; with Soundararajan's proof that no mass escapes on the modular surface (2010), which completes the case of $\mathrm{SL}_2(\mathbb{Z}) \backslash \mathbb{H}$.

## Chapters in the plan

1 From quantum ergodicity to the arithmetic question; 2 Arithmetic hyperbolic surfaces and quaternion algebras; 3 Hecke operators and Hecke-Maass forms; 4 Microlocal lifts and invariant quantum limits; 5 Positive entropy from the Hecke correspondence (Bourgain and Lindenstrauss); 6 Measure rigidity for diagonal flows; 7 Arithmetic quantum unique ergodicity (Lindenstrauss); 8 No escape of mass on the modular surface (Soundararajan); 9 Holomorphic quantum unique ergodicity (Holowinsky and Soundararajan); 10 Quantum variance and L-functions; 11 Graphs, random waves and random matrices; 12 Open problems: rates, sup norms and non-arithmetic surfaces.

## Sources in the plan

Zworski, Semiclassical Analysis (2012); Zelditch, Eigenfunctions of the Laplacian on a Riemannian Manifold (CBMS, 2017); Sarnak, Recent progress on the quantum unique ergodicity conjecture, Bull. AMS (2011).

### Recent research in the plan

Arithmetic quantum unique ergodicity for compact arithmetic surfaces (Lindenstrauss, 2006) and no escape of mass on the modular surface (Soundararajan, 2010); quantum unique ergodicity for holomorphic Hecke eigenforms (Holowinsky and Soundararajan, 2010); quantum variance and its link to central values of L-functions; bounds for sup norms of Hecke-Maass forms; quantum unique ergodicity on large regular graphs and for joint quasimodes (Brooks and Lindenstrauss, 2014); the analytic side, entropy bounds and the fractal uncertainty principle, is in N48. Open: quantum unique ergodicity for non-arithmetic surfaces, and effective rates in the arithmetic case.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, `Mathlib/Dynamics/Ergodic`, `Mathlib/NumberTheory/ModularForms`, `Mathlib/Analysis/Distribution`. Semiclassical measures and Maass forms are not in Mathlib; the milestone is stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
