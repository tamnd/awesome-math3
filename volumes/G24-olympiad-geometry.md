# G24 Olympiad Geometry

This page in Vietnamese: [Tiếng Việt](../vi/volumes/G24-olympiad-geometry.md).

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G24

High school, grades 10 to 12. Status: planned. Size: 350 pages.

## Before and after

Read first: [S24 Precalculus](../volumes/S24-precalculus.md).

Read next: [G2 Classical Geometry](../volumes/G2-classical-geometry.md).

## Why read it

An olympiad problem asks you to prove that three points lie on one line, or that four points lie on one circle, in a figure where no school theorem gives the answer. This volume gives you the tools that solve such problems, from angle chasing to inversion, and teaches you to choose the right tool for the figure in front of you.

**Milestone.** Feuerbach's theorem: the nine-point circle of a triangle touches the incircle and the three excircles. The volume proves it by an inversion that fixes the incircle and one excircle, and again in barycentric coordinates.

## Start here

The books that most chapters of this volume cite.

- [Задачи по планиметрии](https://old.mccme.ru/free-books/prasolov/planim5.pdf) - Viktor V. Prasolov, 2006, book (free), MCCME. Prasolov's Problems in Plane Geometry, fifth Russian edition, about 1900 problems above the school level with full solutions; the plan names its English translation, Problems in Plane and Solid Geometry.
- [Euclidean Geometry in Mathematical Olympiads](https://doi.org/10.5948/9781614444114) - Evan Chen, 2016, book, American Mathematical Society. An olympiad text with chapters on angle chasing, circles, lengths and ratios, complex numbers, barycentric coordinates, inversion, projective geometry and complete quadrilaterals, with hints and selected solutions.
- **Modern Geometry: An Elementary Treatise on the Geometry of the Triangle and the Circle** - Roger A. Johnson, 1929, book, Houghton Mifflin. A classical treatise on the geometry of the triangle and the circle, reprinted by Dover as Advanced Euclidean Geometry; the ISBN is the 2007 Dover printing.

## Chapters in the plan

1 What the school course gives you, and directed angles; 2 Cyclic quadrilaterals and angle chasing; 3 The power of a point and the radical axis; 4 Ceva and Menelaus; 5 The circles of a triangle: the Euler line, the nine-point circle, the incircle, the excircles and the Simson line; 6 Homothety and spiral similarity; 7 Lengths by trigonometry: Ptolemy, Stewart and Ceva in sines; 8 Complex numbers as coordinates; 9 Barycentric coordinates; 10 Inversion; 11 Poles, polars, cross ratio and harmonic division; 12 Pascal, Brianchon and Feuerbach.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Задачи по планиметрии](https://old.mccme.ru/free-books/prasolov/planim5.pdf) - Viktor V. Prasolov, 2006, book (free), MCCME. Prasolov's Problems in Plane Geometry, fifth Russian edition, about 1900 problems above the school level with full solutions; the plan names its English translation, Problems in Plane and Solid Geometry.
- **Modern Geometry: An Elementary Treatise on the Geometry of the Triangle and the Circle** - Roger A. Johnson, 1929, book, Houghton Mifflin. A classical treatise on the geometry of the triangle and the circle, reprinted by Dover as Advanced Euclidean Geometry; the ISBN is the 2007 Dover printing.
- [Euclidean Geometry in Mathematical Olympiads](https://doi.org/10.5948/9781614444114) - Evan Chen, 2016, book, American Mathematical Society. An olympiad text with chapters on angle chasing, circles, lengths and ratios, complex numbers, barycentric coordinates, inversion, projective geometry and complete quadrilaterals, with hints and selected solutions.

## Sources in the plan

Coxeter and Greitzer, Geometry Revisited (1967); Chen, Euclidean Geometry in Mathematical Olympiads (2016); Johnson, Advanced Euclidean Geometry (1929); Prasolov, Problems in Plane and Solid Geometry.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Geometry/Euclidean` (`Circumcenter.lean`, `Incenter`, `NinePointCircle.lean`, `MongePoint.lean`, `Inversion`, `Sphere/Power.lean`, `Sphere/PolePolar.lean`, `Sphere/Ptolemy.lean`, `Sphere/Tangent.lean`, `Angle/Oriented`), `Mathlib/LinearAlgebra/AffineSpace/Ceva.lean`. Feuerbach's theorem is not in Mathlib.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `185b47e`, 27 December 2026, release v0.1.62. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
