# G26 Convex Geometry

This page in Vietnamese: [Tiếng Việt](../vi/volumes/G26-convex-geometry.md).

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G26

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [N6 Measure](../volumes/N6-measure.md).

Read next: [G39 Tropical Geometry](../volumes/G39-tropical-geometry.md), [G42 Asymptotic Convex Geometry](../volumes/G42-asymptotic-convex-geometry.md).

## Why read it

Of all bodies with a given volume, the ball has the least surface area. This volume proves that, and much more, from one idea: the sum of convex bodies. You will see volume behave like a polynomial whose coefficients obey inequalities.

**Milestone.** The Alexandrov-Fenchel inequality for mixed volumes, with the Brunn-Minkowski and isoperimetric inequalities as special cases.

## Start here

The books that most chapters of this volume cite.

- [Convex Bodies: The Brunn-Minkowski Theory](https://doi.org/10.1017/CBO9781139003858) - Rolf Schneider, 2013, book, Cambridge University Press. The second expanded edition of a book on convex bodies, with support functions, mixed volumes, the Alexandrov-Fenchel inequality, the Minkowski problem and valuations.
- [Convex and Discrete Geometry](https://doi.org/10.1007/978-3-540-71133-9) - Peter M. Gruber, 2007, book, Springer. A survey text on convex functions and bodies, the Brunn-Minkowski theory, symmetrization, polytopes, the geometry of numbers and packings.
- [A Course in Convexity](https://doi.org/10.1090/gsm/054) - Alexander Barvinok, 2002, book, American Mathematical Society. A graduate course on convex sets, polarity, the theorems of Helly and Carathéodory, ellipsoids and John's theorem, with applications to optimization and lattices.
- [Lectures on Polytopes](https://doi.org/10.1007/978-1-4613-8431-1) - Günter M. Ziegler, 1995, book, Springer. A graduate text on polytopes, with the Minkowski-Weyl theorem, face lattices, shellings, the Dehn-Sommerville relations, Gale diagrams and fans.

## Chapters in the plan

1 The theorems of Carathéodory, Radon and Helly; 2 Convex bodies, support functions, the Hausdorff metric and the Blaschke selection theorem; 3 Polytopes and the Minkowski-Weyl theorem; 4 The face lattice, Euler's relation, the Dehn-Sommerville relations and shellings; 5 The Brunn-Minkowski inequality; 6 Mixed volumes and Steiner's formula; 7 The Alexandrov-Fenchel inequality; 8 The isoperimetric inequality and symmetrization; 9 John's theorem on the ellipsoid of maximal volume; 10 Polar bodies and the Blaschke-Santaló inequality; 11 The Minkowski problem; 12 Valuations and Hadwiger's theorem.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Lectures on Polytopes](https://doi.org/10.1007/978-1-4613-8431-1) - Günter M. Ziegler, 1995, book, Springer. A graduate text on polytopes, with the Minkowski-Weyl theorem, face lattices, shellings, the Dehn-Sommerville relations, Gale diagrams and fans.
- [A Course in Convexity](https://doi.org/10.1090/gsm/054) - Alexander Barvinok, 2002, book, American Mathematical Society. A graduate course on convex sets, polarity, the theorems of Helly and Carathéodory, ellipsoids and John's theorem, with applications to optimization and lattices.
- [Convex and Discrete Geometry](https://doi.org/10.1007/978-3-540-71133-9) - Peter M. Gruber, 2007, book, Springer. A survey text on convex functions and bodies, the Brunn-Minkowski theory, symmetrization, polytopes, the geometry of numbers and packings.
- [Convex Bodies: The Brunn-Minkowski Theory](https://doi.org/10.1017/CBO9781139003858) - Rolf Schneider, 2013, book, Cambridge University Press. The second expanded edition of a book on convex bodies, with support functions, mixed volumes, the Alexandrov-Fenchel inequality, the Minkowski problem and valuations.

## Sources in the plan

Schneider, Convex Bodies: The Brunn-Minkowski Theory (2014); Ziegler, Lectures on Polytopes (1995); Gruber, Convex and Discrete Geometry (2007); Barvinok, A Course in Convexity (2002).

### Recent research in the plan

A counterexample to the Hirsch conjecture on the diameter of polytopes (Santos, 2012). The g-conjecture for simplicial spheres (Adiprasito, 2018; another proof by Papadakis and Petrotou). The extremal polytopes of the Alexandrov-Fenchel inequality (Shenfeld and van Handel, 2023). The log-Brunn-Minkowski inequality in the plane and its conjecture in higher dimensions (Böröczky, Lutwak, Yang and Zhang, 2012). Mahler's conjecture for symmetric bodies in dimension 3 (Iriyeh and Shibata, 2020). As of December 2026 no refereed proof is known of these two conjectures in every dimension; preprints of OpenAI of September 2026 claim both. G42 continues in high dimension.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Convex` (`Hull`, `Caratheodory.lean`, `Radon.lean` with Helly's theorem, `KreinMilman.lean`, `Body.lean`, `Gauge.lean`, `Cone`, `Exposed.lean`, `Extreme.lean`), `Mathlib/MeasureTheory/Group/GeometryOfNumbers.lean`. There is no Brunn-Minkowski inequality and there are no mixed volumes.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
