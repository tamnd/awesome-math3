# G25 Incidence Geometry and Buildings

This page in Vietnamese: [Tiếng Việt](../vi/volumes/G25-incidence-geometry-and-buildings.md).

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G25

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [G2 Classical Geometry](../volumes/G2-classical-geometry.md), [A7 Commutative Algebra](../volumes/A7-commutative-algebra.md).

## Why read it

Which axioms on points and lines force a projective plane to come from a field? This volume answers that question, then goes on to finite planes and to buildings, the geometries that Tits made for every group of Lie type. You will see a theorem of algebra, the fundamental theorem of projective geometry, come out of axioms about incidence and nothing else.

**Milestone.** The Feit-Higman theorem: a finite thick generalized n-gon exists only for n = 2, 3, 4, 6 or 8.

## Start here

The books that most chapters of this volume cite.

- [Buildings](https://doi.org/10.1007/978-0-387-78835-7) - Peter Abramenko and Kenneth S. Brown, 2008, book, Springer. A graduate text on Coxeter groups, chamber systems, buildings and BN-pairs, with the Bruhat-Tits building of SL_n over a field with a discrete valuation.
- **Projective Geometry: From Foundations to Applications** - Albrecht Beutelspacher and Ute Rosenbaum, 1998, book, Cambridge University Press. An undergraduate text on the axioms of projective planes and spaces, coordinates, quadrics and polar spaces, with applications of finite geometry to codes and cryptography.
- [Generalized Polygons](https://doi.org/10.1007/978-3-0348-0271-0) - Hendrik Van Maldeghem, 1998, book, Birkhäuser. A book on generalized polygons, with the classical polygons, the Moufang condition, ovoids and spreads, characterizations and topological polygons.
- **Projective Planes** - D. R. Hughes and F. C. Piper, 1973, book, Springer-Verlag. A graduate text on projective planes, with coordinatization by ternary rings, collineations, the theorems of Desargues and Pappus, and non-Desarguesian and finite planes.

## Chapters in the plan

1 Axioms for projective planes; 2 Desargues, Pappus and coordinates from a division ring; 3 Projective spaces and the Veblen-Young theorem; 4 The fundamental theorem of projective geometry; 5 Finite projective planes, the Bruck-Ryser theorem and the plane of order 10; 6 Non-Desarguesian planes; 7 Polar spaces; 8 Generalized polygons; 9 The Feit-Higman theorem; 10 Coxeter groups and chamber systems; 11 Buildings and BN-pairs; 12 The Bruhat-Tits tree of SL_2 over a field with a discrete valuation.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- **Projective Planes** - D. R. Hughes and F. C. Piper, 1973, book, Springer-Verlag. A graduate text on projective planes, with coordinatization by ternary rings, collineations, the theorems of Desargues and Pappus, and non-Desarguesian and finite planes.
- **Projective Geometry: From Foundations to Applications** - Albrecht Beutelspacher and Ute Rosenbaum, 1998, book, Cambridge University Press. An undergraduate text on the axioms of projective planes and spaces, coordinates, quadrics and polar spaces, with applications of finite geometry to codes and cryptography.
- [Generalized Polygons](https://doi.org/10.1007/978-3-0348-0271-0) - Hendrik Van Maldeghem, 1998, book, Birkhäuser. A book on generalized polygons, with the classical polygons, the Moufang condition, ovoids and spreads, characterizations and topological polygons.
- [Buildings](https://doi.org/10.1007/978-0-387-78835-7) - Peter Abramenko and Kenneth S. Brown, 2008, book, Springer. A graduate text on Coxeter groups, chamber systems, buildings and BN-pairs, with the Bruhat-Tits building of SL_n over a field with a discrete valuation.

## Sources in the plan

Hughes and Piper, Projective Planes (1973); Beutelspacher and Rosenbaum, Projective Geometry (1998); Van Maldeghem, Generalized Polygons (1998); Abramenko and Brown, Buildings (2008).

### Recent research in the plan

A second proof that no projective plane of order 10 exists, by a SAT solver with a checkable certificate (Bright, Cheung, Stevens, Kotsireas and Ganesh, 2021). The classification of Moufang polygons (Tits and Weiss, 2002) and the theory of descent in buildings (Mühlherr, Petersson and Weiss, 2015). Ramanujan complexes, built as quotients of Bruhat-Tits buildings (Lubotzky, Samuels and Vishne, 2005), and their use for high-dimensional expanders. Open: does every finite projective plane have prime power order, and is every finite plane of prime order Desarguesian?

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/LinearAlgebra/Projectivization`, `Mathlib/Combinatorics/Configuration.lean` (projective planes as configurations), `Mathlib/GroupTheory/Coxeter`. There are no buildings.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
