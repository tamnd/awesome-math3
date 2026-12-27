# G31 Hyperbolic 3-Manifolds

This page in Vietnamese: [Tiếng Việt](../vi/volumes/G31-hyperbolic-3-manifolds.md).

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G31

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [G6 Riemann Surfaces](../volumes/G6-riemann-surfaces.md), [G18 Low-Dimensional Topology](../volumes/G18-low-dimensional-topology.md).

## Why read it

Most 3-manifolds are hyperbolic, and their geometry knows their topology. This volume takes you from Kleinian groups to the answers to Thurston's last open questions: every closed hyperbolic 3-manifold has a finite cover that contains an embedded incompressible surface, and one that fibres over the circle.

**Milestone.** Agol's virtual Haken theorem (2013): every closed hyperbolic 3-manifold has a finite cover that is Haken, and one that fibres over the circle.

## Start here

The books that most chapters of this volume cite.

- [3-Manifold Groups](https://doi.org/10.4171/154) - Matthias Aschenbrenner, Stefan Friedl and others, 2015, book (free), European Mathematical Society. Collects the properties of fundamental groups of 3-manifolds after geometrization and the work of Agol and Wise, with diagrams that show how the results depend on each other.
- [Hyperbolic Manifolds: An Introduction in 2 and 3 Dimensions](https://doi.org/10.1017/CBO9781316337776) - Albert Marden, 2016, book, Cambridge University Press. Introduces hyperbolic 2- and 3-manifolds and Kleinian groups, then explains the main theorems of chapters 1 to 8 without long formal proofs, with colour pictures and exercises at the end of each chapter.
- [Lectures on Hyperbolic Geometry](https://doi.org/10.1007/978-3-642-58158-8) - Riccardo Benedetti and Carlo Petronio, 1992, book, Springer. A graduate text on hyperbolic space, the Margulis lemma, Mostow rigidity, the thick and thin parts, and Thurston's hyperbolic Dehn filling theorem, with complete proofs for chapters 1 and 6.

## Chapters in the plan

1 Hyperbolic space and PSL_2(C); 2 Kleinian groups and their limit sets; 3 Ahlfors finiteness; 4 Deformation spaces and Ahlfors-Bers theory; 5 Thurston's hyperbolization of Haken manifolds; 6 Hyperbolic Dehn filling; 7 Tameness; 8 The ending lamination theorem; 9 Surface subgroups (Kahn and Markovic); 10 Cube complexes and the virtual Haken theorem; 11 Virtual fibering and the Thurston norm; 12 Profinite rigidity.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [3-Manifold Groups](https://doi.org/10.4171/154) - Matthias Aschenbrenner, Stefan Friedl and others, 2015, book (free), European Mathematical Society. Collects the properties of fundamental groups of 3-manifolds after geometrization and the work of Agol and Wise, with diagrams that show how the results depend on each other.
- [Lectures on Hyperbolic Geometry](https://doi.org/10.1007/978-3-642-58158-8) - Riccardo Benedetti and Carlo Petronio, 1992, book, Springer. A graduate text on hyperbolic space, the Margulis lemma, Mostow rigidity, the thick and thin parts, and Thurston's hyperbolic Dehn filling theorem, with complete proofs for chapters 1 and 6.
- [Hyperbolic Manifolds: An Introduction in 2 and 3 Dimensions](https://doi.org/10.1017/CBO9781316337776) - Albert Marden, 2016, book, Cambridge University Press. Introduces hyperbolic 2- and 3-manifolds and Kleinian groups, then explains the main theorems of chapters 1 to 8 without long formal proofs, with colour pictures and exercises at the end of each chapter.

## Sources in the plan

Benedetti and Petronio, Lectures on Hyperbolic Geometry (1992); Marden, Hyperbolic Manifolds (2016); Aschenbrenner, Friedl and Wilton, 3-Manifold Groups (2015); Wise, The Structure of Groups with a Quasiconvex Hierarchy (2021).

### Recent research in the plan

Every closed hyperbolic 3-manifold contains an immersed essential surface (Kahn and Markovic, 2012), and the Ehrenpreis conjecture (Kahn and Markovic, 2015). The ending lamination theorem (Brock, Canary and Minsky, 2012). Tameness of hyperbolic 3-manifolds (Agol; Calegari and Gabai, 2006). The virtual Haken and virtual fibering theorems (Agol, 2013, with Wise). Some arithmetic Kleinian groups are profinitely rigid among all finitely generated residually finite groups (Bridson, McReynolds, Reid and Spitler, 2020); finite quotients distinguish the geometry of a 3-manifold (Wilton and Zalesskii, 2017). Open: whether every hyperbolic 3-manifold is profinitely rigid, and the volume conjecture.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Complex/UpperHalfPlane` (the hyperbolic plane), `Mathlib/LinearAlgebra/Projectivization/PSL`. Little support in dimension 3.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
