# G30 Lattices and Rigidity

This page in Vietnamese: [Tiếng Việt](../vi/volumes/G30-lattices-and-rigidity.md).

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G30

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [G8 Riemannian Geometry](../volumes/G8-riemannian-geometry.md), [G17 Geometric Group Theory](../volumes/G17-geometric-group-theory.md), [A11 Algebraic Groups](../volumes/A11-algebraic-groups.md), [X8 Homogeneous Dynamics](../volumes/X8-homogeneous-dynamics.md).

## Why read it

A lattice in a Lie group is a discrete subgroup with a quotient of finite volume, as SL_n(Z) in SL_n(R). This volume shows you that in higher rank such groups are rigid: their actions, their quotients and their abstract structure are all fixed by arithmetic, as Margulis proved.

**Milestone.** Margulis's arithmeticity theorem: every irreducible lattice in a semisimple Lie group of real rank at least 2 is arithmetic.

## Start here

The books that most chapters of this volume cite.

- [Introduction to Arithmetic Groups](https://arxiv.org/abs/math/0106063) - Dave Witte Morris, 2015, book (free), Deductive Press. A free textbook on lattices in semisimple Lie groups, with SL_n(Z), Borel density, reduction theory, Moore ergodicity, property (T), superrigidity and the Margulis arithmeticity theorem, written for readers who meet these results for the first time.
- [Ergodic Theory and Semisimple Groups](https://doi.org/10.1007/978-1-4684-9488-4) - Robert J. Zimmer, 1984, book, Birkhäuser. Gives the ergodic theory that the volume uses for lattices, with Moore's ergodicity theorem, amenable actions, boundary maps and a complete proof of Margulis superrigidity and arithmeticity, and it starts the program of Zimmer on lattice actions.

## Chapters in the plan

1 Lattices from G12: SL_n(Z) and cocompact lattices from quadratic forms; 2 Borel density; 3 The theorem of Borel and Harish-Chandra; 4 Reduction theory and Siegel sets; 5 Moore's ergodicity theorem and the ergodicity of lattice actions, from the Howe-Moore theorem of X8; 6 Kazhdan's theorem: lattices in higher rank have property (T); 7 Margulis's normal subgroup theorem; 8 Boundary maps and Furstenberg's lemma; 9 Margulis superrigidity; 10 Arithmeticity; 11 Rank one: non-arithmetic lattices in SO(n,1) (Gromov and Piatetski-Shapiro) and the statement of superrigidity for Sp(n,1); 12 The Zimmer program.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Introduction to Arithmetic Groups](https://arxiv.org/abs/math/0106063) - Dave Witte Morris, 2015, book (free), Deductive Press. A free textbook on lattices in semisimple Lie groups, with SL_n(Z), Borel density, reduction theory, Moore ergodicity, property (T), superrigidity and the Margulis arithmeticity theorem, written for readers who meet these results for the first time.
- [Ergodic Theory and Semisimple Groups](https://doi.org/10.1007/978-1-4684-9488-4) - Robert J. Zimmer, 1984, book, Birkhäuser. Gives the ergodic theory that the volume uses for lattices, with Moore's ergodicity theorem, amenable actions, boundary maps and a complete proof of Margulis superrigidity and arithmeticity, and it starts the program of Zimmer on lattice actions.
- [Arithmeticity, superrigidity, and totally geodesic submanifolds](https://arxiv.org/abs/1903.08467) - Uri Bader, David Fisher and others, 2021, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2021.193.3.4). Proves that a finite-volume real hyperbolic manifold with infinitely many maximal totally geodesic submanifolds is arithmetic, with a new superrigidity theorem in rank one that links chapters 9 to 11.
- [Zimmer's conjecture: Subexponential growth, measure rigidity, and strong property (T)](https://arxiv.org/abs/1608.04995) - Aaron Brown, David Fisher and others, 2022, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2022.196.3.1). Proves Zimmer's conjecture for actions of cocompact lattices in SL_n(R) on low-dimensional manifolds, the result that chapter 12 states, and shows how measure rigidity and strong property (T) work together.

## Sources in the plan

Morris, Introduction to Arithmetic Groups (2015); Zimmer, Ergodic Theory and Semisimple Groups (1984); Margulis, Discrete Subgroups of Semisimple Lie Groups (1991); Bekka, de la Harpe and Valette, Kazhdan's Property (T) (2008).

## People

The people whose works this volume cites most, and the people chosen for it.

- **David Fisher** - Volumes: [G30](../volumes/G30-lattices-and-rigidity.md). Cited works: 2.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Zimmer's conjecture: Subexponential growth, measure rigidity, and strong property (T)](https://arxiv.org/abs/1608.04995) - Aaron Brown, David Fisher and others, 2022, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2022.196.3.1). Proves Zimmer's conjecture for actions of cocompact lattices in SL_n(R) on low-dimensional manifolds, the result that chapter 12 states, and shows how measure rigidity and strong property (T) work together.
- [Arithmeticity, superrigidity, and totally geodesic submanifolds](https://arxiv.org/abs/1903.08467) - Uri Bader, David Fisher and others, 2021, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2021.193.3.4). Proves that a finite-volume real hyperbolic manifold with infinitely many maximal totally geodesic submanifolds is arithmetic, with a new superrigidity theorem in rank one that links chapters 9 to 11.

### Recent research in the plan

The proof of Zimmer's conjecture for actions of cocompact lattices in SL_n(R) (Brown, Fisher and Hurtado, 2022). Arithmeticity of hyperbolic manifolds with infinitely many maximal totally geodesic submanifolds (Bader, Fisher, Miller and Stover, 2021), and in dimension 3 by Margulis and Mohammadi. The growth of L^2-invariants for sequences of lattices (Abert, Bergeron, Biringer, Gelander, Nikolov, Raimbault and Samet, 2017). Stationary measures on homogeneous spaces (Benoist and Quint, 2011). Open: Zimmer's conjecture for non-uniform lattices in full, and whether lattices in higher rank are profinitely rigid.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/MeasureTheory/Measure/Haar`, `Mathlib/MeasureTheory/Group/FundamentalDomain.lean`, `Mathlib/NumberTheory/Modular.lean` (the fundamental domain of SL_2(Z)). Little support beyond these.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
