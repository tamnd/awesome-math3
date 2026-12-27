# X12 Quantum Topology

This page in Vietnamese: [Tiếng Việt](../vi/volumes/X12-quantum-topology.md).

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X12

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [X7 Topological Field Theory](../volumes/X7-topological-field-theory.md), [A12 Geometric Representation Theory](../volumes/A12-geometric-representation-theory.md), [G21 Gauge Theory](../volumes/G21-gauge-theory.md).

## Why read it

The Jones polynomial came from operator algebras, and its explanation came from quantum groups and physics. Its categorification, Khovanov homology, then detected the unknot and gave a combinatorial proof of a theorem from gauge theory. This volume joins knot theory, representation theory, gauge theory and physics.

**Milestone.** The theorem of Kronheimer and Mrowka (2011): Khovanov homology detects the unknot; with Rasmussen's combinatorial proof of the Milnor conjecture on the slice genus of torus knots as the second use of knot homology.

## Start here

The books that most chapters of this volume cite.

- [Quantum Invariants of Knots and 3-Manifolds](https://doi.org/10.1515/9783110435221) - Vladimir G. Turaev, 2016, book, De Gruyter. Builds invariants of knots and 3-manifolds and topological quantum field theories from modular categories, after the work of Reshetikhin and Turaev.
- [Quantum Invariants](https://doi.org/10.1142/4746) - Tomotada Ohtsuki, 2001, book, World Scientific. A textbook on the Jones polynomial, quantum groups and the Reshetikhin-Turaev invariants of links and 3-manifolds, with Vassiliev invariants and the Kontsevich integral, for chapters 1 and 2.

## Chapters in the plan

1 The Jones polynomial and the Kauffman bracket; 2 Quantum groups and the Reshetikhin-Turaev link invariants; 3 Khovanov homology; 4 Rasmussen's invariant and the slice genus; 5 Instanton and Heegaard Floer homology of knots; 6 Khovanov homology detects the unknot (Kronheimer-Mrowka); 7 Categorification of quantum groups (Khovanov-Lauda, Rouquier) and Webster's knot homologies; 8 Stable homotopy refinements (Lipshitz-Sarkar); 9 Skein modules and skein lasagna modules of 4-manifolds; 10 The volume conjecture and quantum modularity; 11 3-manifold invariants from vertex algebras; 12 Open problems: does the Jones polynomial detect the unknot.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Quantum Invariants](https://doi.org/10.1142/4746) - Tomotada Ohtsuki, 2001, book, World Scientific. A textbook on the Jones polynomial, quantum groups and the Reshetikhin-Turaev invariants of links and 3-manifolds, with Vassiliev invariants and the Kontsevich integral, for chapters 1 and 2.
- [Quantum Invariants of Knots and 3-Manifolds](https://doi.org/10.1515/9783110435221) - Vladimir G. Turaev, 2016, book, De Gruyter. Builds invariants of knots and 3-manifolds and topological quantum field theories from modular categories, after the work of Reshetikhin and Turaev.
- [On Khovanov's categorification of the Jones polynomial](https://arxiv.org/abs/math/0201043) - Dror Bar-Natan, 2002, article (free), Algebraic & Geometric Topology. [doi](https://doi.org/10.2140/agt.2002.2.337). Explains Khovanov homology through the cube of resolutions, computes it by program for all prime knots up to 11 crossings, and shows that it separates knots that the Jones polynomial does not separate.
- [Knot polynomials and knot homologies](https://arxiv.org/abs/math/0504045) - Jacob Rasmussen, 2005, chapter (free), Geometry and Topology of Manifolds. [doi](https://doi.org/10.1090/fic/047/17). A survey that sets Khovanov homology and knot Floer homology beside the Jones, HOMFLY and Alexander polynomials they categorify, for chapters 1, 3 and 5.
- [Khovanov homology is an unknot-detector](https://arxiv.org/abs/1005.4346) - P. B. Kronheimer and T. S. Mrowka, 2011, article (free), Publications Mathématiques de l'IHÉS. [doi](https://doi.org/10.1007/s10240-010-0030-y). Proves the milestone of the volume, that Khovanov homology detects the unknot, through a spectral sequence to singular instanton homology, the subject of chapters 5 and 6.

## Sources in the plan

Ohtsuki, Quantum Invariants (2002); Turaev, Quantum Invariants of Knots and 3-Manifolds (2016); Bar-Natan, On Khovanov's categorification of the Jones polynomial, Algebr. Geom. Topol. (2002).

## Courses

- [MAT1350F Algebraic Knot Theory and Computation](https://www.math.toronto.edu/~drorbn/classes/21-1350-KnotTheory/) - University of Toronto, Dror Bar-Natan, Fall 2021, notes, video (free). Videos and handouts of a graduate course on knot invariants with good algebraic properties, with the Yang-Baxter equation, Hopf algebras and code that computes the invariants.

### Recent research in the plan

Unknot detection by Khovanov homology (Kronheimer and Mrowka, 2011); Rasmussen's invariant and the slice genus (2010); Piccirillo's proof that the Conway knot is not slice (2020); a Khovanov stable homotopy type (Lipshitz and Sarkar, 2014); Webster's knot invariants from categorified quantum groups; the 3-manifold invariants $\hat{Z}$ of Gukov, Pei, Putrov and Vafa and their predictions; the theorem of Ren and Willis that skein lasagna modules from Khovanov homology detect exotic smooth structures on 4-manifolds (2024 preprint); the volume conjecture, open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: Mathlib has no knots or links. `Mathlib/CategoryTheory/Monoidal/Braided` and `Mathlib/Algebra/Lie` give the algebra; the milestone is stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
