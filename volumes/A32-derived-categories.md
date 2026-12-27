# A32 Derived Categories

This page in Vietnamese: [Tiếng Việt](../vi/volumes/A32-derived-categories.md).

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A32

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [G14 Cohomology of Schemes](../volumes/G14-cohomology-of-schemes.md).

## Why read it

Two different varieties can have the same derived category of coherent sheaves, and the derived category often shows more of the birational geometry and moduli than the variety itself. This volume builds the tools, Fourier-Mukai transforms, semiorthogonal decompositions and stability conditions, and applies them to abelian varieties, K3 surfaces and cubic fourfolds.

**Milestone.** Orlov's representability theorem (1997): every exact equivalence between the derived categories of two smooth projective varieties is a Fourier-Mukai transform.

## Start here

The books that most chapters of this volume cite.

- [Fourier-Mukai and Nahm Transforms in Geometry and Mathematical Physics](https://doi.org/10.1007/b11801) - Claudio Bartocci, Ugo Bruzzo and others, 2009, book, Birkhäuser Boston. Treats Fourier-Mukai transforms together with the Nahm transform of instantons, and shows their uses in moduli of sheaves and in mathematical physics.
- [Fourier-Mukai Transforms in Algebraic Geometry](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001) - D. Huybrechts, 2006, book, Oxford University Press. A text on derived categories of coherent sheaves, with Orlov's theorem, the Bondal-Orlov reconstruction and the derived categories of K3 and abelian surfaces.

## Chapters in the plan

1 The derived category of a variety; 2 Fourier-Mukai transforms; 3 Serre functors and the Bondal-Orlov reconstruction theorem; 4 Exceptional collections and Beilinson's theorem for projective space; 5 Semiorthogonal decompositions; 6 Mukai's equivalence for abelian varieties; 7 Derived equivalences of K3 surfaces; 8 Flops and derived equivalence; 9 Dg enhancements and their uniqueness; 10 Bridgeland stability conditions; 11 Stability conditions on surfaces and threefolds; 12 Kuznetsov components of cubic fourfolds.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Fourier-Mukai Transforms in Algebraic Geometry](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001) - D. Huybrechts, 2006, book, Oxford University Press. A text on derived categories of coherent sheaves, with Orlov's theorem, the Bondal-Orlov reconstruction and the derived categories of K3 and abelian surfaces.
- [Fourier-Mukai and Nahm Transforms in Geometry and Mathematical Physics](https://doi.org/10.1007/b11801) - Claudio Bartocci, Ugo Bruzzo and others, 2009, book, Birkhäuser Boston. Treats Fourier-Mukai transforms together with the Nahm transform of instantons, and shows their uses in moduli of sheaves and in mathematical physics.
- [Equivalences of derived categories and K3 surfaces](https://doi.org/10.1007/BF02399195) - D. O. Orlov, 1997, article (free), Journal of Mathematical Sciences. The paper that proves that every equivalence of derived categories of smooth projective varieties is a Fourier-Mukai transform, and describes the derived equivalent K3 surfaces.
- [Stability conditions on triangulated categories](https://doi.org/10.4007/annals.2007.166.317) - Tom Bridgeland, 2007, article (free), Annals of Mathematics. Defines stability conditions on a triangulated category and proves that they form a complex manifold.
- [Lectures on Bridgeland Stability](https://arxiv.org/abs/1607.01262) - Emanuele Macrì and Benjamin Schmidt, 2017, lecture notes (free), Lecture notes. Free lecture notes that build Bridgeland stability on surfaces step by step, with tilting, the Bogomolov inequality and wall crossing.

## Sources in the plan

Huybrechts, Fourier-Mukai Transforms in Algebraic Geometry (2006); Bartocci, Bruzzo and Hernández Ruipérez, Fourier-Mukai and Nahm Transforms in Geometry and Mathematical Physics (2009); Macrì and Schmidt, Lectures on Bridgeland stability (2017).

### Recent research in the plan

Bridgeland's space of stability conditions (2007) and its study on surfaces; the uniqueness of dg enhancements (Lunts and Orlov, 2010); stability conditions on the quintic threefold (Chunyi Li, 2019); stability conditions in families (Bayer, Lahoz, Macrì, Nuer, Perry and Stellari, 2021) and the hyper-Kähler moduli spaces of Kuznetsov components; the Kuznetsov component and rationality of cubic fourfolds (Addington and Thomas, 2014); bounded t-structures and negative K-theory (Antieau, Gepner and Heller, 2019).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/Algebra/Homology/DerivedCategory`, `Mathlib/CategoryTheory/Triangulated`, `Mathlib/AlgebraicGeometry`. Coherent sheaves and Fourier-Mukai transforms are not in Mathlib.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
