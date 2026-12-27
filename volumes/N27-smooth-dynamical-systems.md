# N27 Smooth Dynamical Systems

This page in Vietnamese: [Tiếng Việt](../vi/volumes/N27-smooth-dynamical-systems.md).

[Awesome Math 3.0](../README.md) / [Analysis](../shelves/N-analysis.md) / N27

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [N16 Ergodic Theory](../volumes/N16-ergodic-theory.md), [G4 Manifolds](../volumes/G4-manifolds.md).

Read next: [N42 Smooth Ergodic Theory and Rigidity](../volumes/N42-smooth-ergodic-theory-rigidity.md), [N48 Quantum Chaos and Scattering Resonances](../volumes/N48-quantum-chaos-scattering-resonances.md).

## Why read it

N10 shows chaos in examples. This volume gives the general theory for smooth maps and flows: hyperbolic systems, which are chaotic and stable at the same time, the symbolic codings that make them computable, and the invariant measures that describe their statistics.

**Milestone.** Anosov's theorem that Anosov diffeomorphisms are structurally stable, with Bowen's Markov partitions and the unique equilibrium states they give.

## Start here

The books that most chapters of this volume cite.

- [Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms](https://doi.org/10.1007/BFb0081279) - Rufus Bowen, 1975, book, Springer. A short text that builds Gibbs measures and equilibrium states for Axiom A diffeomorphisms with Markov partitions and symbolic dynamics.

## Chapters in the plan

1 Hyperbolic fixed points and the stable manifold theorem; 2 Hyperbolic sets and shadowing; 3 Anosov diffeomorphisms and flows; 4 Structural stability; 5 Axiom A and Smale's spectral decomposition; 6 Markov partitions and symbolic coding; 7 Thermodynamic formalism: pressure and equilibrium states; 8 SRB measures; 9 Circle diffeomorphisms and Denjoy's theorem; 10 Normal forms and center manifolds; 11 Local bifurcations; 12 KAM theory; 13 Partial hyperbolicity.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms](https://doi.org/10.1007/BFb0081279) - Rufus Bowen, 1975, book, Springer. A short text that builds Gibbs measures and equilibrium states for Axiom A diffeomorphisms with Markov partitions and symbolic dynamics.
- [Symbolic dynamics for surface diffeomorphisms with positive entropy](https://arxiv.org/abs/1105.1650) - Omri Sarig, 2013, article (free), Journal of the American Mathematical Society. [doi](https://doi.org/10.1090/S0894-0347-2012-00758-9). Builds countable Markov partitions for surface diffeomorphisms with positive topological entropy and uses them to count periodic points and measures of maximal entropy.
- [Measures of maximal entropy for surface diffeomorphisms](https://arxiv.org/abs/1811.02240) - Jérôme Buzzi, Sylvain Crovisier and others, 2022, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2022.195.2.2). Proves that a smooth surface diffeomorphism with positive entropy has finitely many ergodic measures of maximal entropy, and only one in the topologically transitive case.
- [Smooth mixing Anosov flows in dimension three are exponentially mixing](https://arxiv.org/abs/2006.04293) - Masato Tsujii and Zhiyuan Zhang, 2023, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2023.197.1.2). Proves that a smooth topologically mixing Anosov flow on a 3-manifold mixes at an exponential rate, with transfer operators on anisotropic spaces.

## Sources in the plan

Katok and Hasselblatt, *Introduction to the Modern Theory of Dynamical Systems* (1995); Bowen, *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms* (1975); Palis and de Melo, *Geometric Theory of Dynamical Systems* (1982); Guckenheimer and Holmes, *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields* (1983).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Omri Sarig** - Volumes: [N27](../volumes/N27-smooth-dynamical-systems.md), [N42](../volumes/N42-smooth-ergodic-theory-rigidity.md). Cited works: 2.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Smooth mixing Anosov flows in dimension three are exponentially mixing](https://arxiv.org/abs/2006.04293) - Masato Tsujii and Zhiyuan Zhang, 2023, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2023.197.1.2). Proves that a smooth topologically mixing Anosov flow on a 3-manifold mixes at an exponential rate, with transfer operators on anisotropic spaces.
- [Measures of maximal entropy for surface diffeomorphisms](https://arxiv.org/abs/1811.02240) - Jérôme Buzzi, Sylvain Crovisier and others, 2022, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2022.195.2.2). Proves that a smooth surface diffeomorphism with positive entropy has finitely many ergodic measures of maximal entropy, and only one in the topologically transitive case.

### Recent research in the plan

Sarig (Journal of the AMS, 2013) built countable Markov partitions for surface diffeomorphisms with positive entropy. Buzzi, Crovisier and Sarig (Annals of Mathematics, 2022) proved that C^∞ surface diffeomorphisms with positive entropy have finitely many ergodic measures of maximal entropy. Tsujii and Zhang proved exponential mixing for 3-dimensional Anosov flows that are not suspensions.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Dynamics` (`Flow.lean`, `Circle/RotationNumber`, `TopologicalEntropy`), `Mathlib/Geometry/Manifold`; little support for hyperbolic dynamics.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
