# X1 Higher Categories

This page in Vietnamese: [Tiếng Việt](../vi/volumes/X1-higher-categories.md).

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X1

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [G10 Homotopy Theory](../volumes/G10-homotopy-theory.md).

Read next: [A33 Trace Methods](../volumes/A33-trace-methods.md), [X2 Derived Algebraic Geometry](../volumes/X2-derived-algebraic-geometry.md), [X7 Topological Field Theory](../volumes/X7-topological-field-theory.md), [X10 Chromatic Homotopy Theory](../volumes/X10-chromatic-homotopy-theory.md).

## Why read it

Derived categories forget too much: a cone is not functorial, and homotopy limits do not exist in them. ∞-categories keep the missing information, and since Lurie's books they are the working language of algebraic topology, derived algebraic geometry and the geometric Langlands program. This volume teaches that language so that X2, X4, X7 and X10 can use it.

**Milestone.** The stable ∞-category of spectra as the stabilization of the ∞-category of spaces, with the theorem that the homotopy category of every stable ∞-category is triangulated (Lurie, Higher Algebra, chapter 1).

## Start here

The books that most chapters of this volume cite.

- [Higher Categories and Homotopical Algebra](https://cisinski.app.uni-regensburg.de/CatLR.pdf) - Denis-Charles Cisinski, 2019, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/9781108588737). Develops infinity-categories from the Joyal model structure, with functors, adjunctions, limits and localization, and gives a second route through chapters 1 to 5; the author gives a free pre-publication version.
- [Higher Topos Theory](https://arxiv.org/abs/math/0608040) - Jacob Lurie, 2009, book (free), Princeton University Press. [doi](https://doi.org/10.1515/9781400830558). Develops the theory of (∞,1)-toposes, with a form of the theorem of Giraud for them. DOI checked with Crossref on 29 December 2026.
- [Introduction to Infinity-Categories](https://doi.org/10.1007/978-3-030-61524-6) - Markus Land, 2021, book, Birkhäuser. A textbook from Regensburg courses that goes from simplicial sets and Joyal's quasi-categories to Kan complexes, cocartesian fibrations, limits and colimits and adjunctions, and is a short first route through chapters 1 to 4.

## Chapters in the plan

1 Simplicial sets revisited; 2 Quasi-categories (Joyal); 3 Functors, limits and colimits in ∞-categories; 4 Adjunctions; 5 Straightening and unstraightening; 6 Presentable ∞-categories; 7 Stable ∞-categories; 8 Spectra as a stable ∞-category; 9 ∞-operads and $E_n$-algebras; 10 (∞,2)-categories in outline; 11 Higher categories in Lean: the state of `Mathlib/AlgebraicTopology/Quasicategory` and what is missing.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Higher Topos Theory](https://arxiv.org/abs/math/0608040) - Jacob Lurie, 2009, book (free), Princeton University Press. [doi](https://doi.org/10.1515/9781400830558). Develops the theory of (∞,1)-toposes, with a form of the theorem of Giraud for them. DOI checked with Crossref on 29 December 2026.
- [Higher Categories and Homotopical Algebra](https://cisinski.app.uni-regensburg.de/CatLR.pdf) - Denis-Charles Cisinski, 2019, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/9781108588737). Develops infinity-categories from the Joyal model structure, with functors, adjunctions, limits and localization, and gives a second route through chapters 1 to 5; the author gives a free pre-publication version.
- [Introduction to Infinity-Categories](https://doi.org/10.1007/978-3-030-61524-6) - Markus Land, 2021, book, Birkhäuser. A textbook from Regensburg courses that goes from simplicial sets and Joyal's quasi-categories to Kan complexes, cocartesian fibrations, limits and colimits and adjunctions, and is a short first route through chapters 1 to 4.
- [Higher Algebra](https://www.math.ias.edu/~lurie/papers/HA.pdf) - Jacob Lurie, 2017, lecture notes (free). Chapter 1 proves that the homotopy category of a stable infinity-category is triangulated and builds spectra, which is the milestone of the volume, and later chapters treat infinity-operads and E_n-algebras for chapters 7 to 9.

## Sources in the plan

Lurie, Higher Topos Theory (2009); Cisinski, Higher Categories and Homotopical Algebra (2019); Land, Introduction to Infinity-Categories (2021).

## Courses

- [595 Higher Category Theory and Quasicategories](https://rezk.web.illinois.edu/595-sp22/math-595-sp22.html) - University of Illinois Urbana-Champaign, Charles Rezk, Spring 2022, notes (free). Course page with the full notes on quasicategories, from simplicial sets and the nerve of a category to inner horns, functor categories and lifting arguments.

## People

The people whose works this volume cites most, and the people chosen for it.

- **Jacob Lurie** - Volumes: [F10](../volumes/F10-topos-theory.md), [X1](../volumes/X1-higher-categories.md), [X2](../volumes/X2-derived-algebraic-geometry.md), [X7](../volumes/X7-topological-field-theory.md), [X10](../volumes/X10-chromatic-homotopy-theory.md). Cited works: 5.

## Recent research in the plan

Lurie's Higher Topos Theory (2009), Higher Algebra (2017 version) and the online book Kerodon; the unicity theorem for theories of (∞,n)-categories of Barwick and Schommer-Pries (2021); the model-independent treatment of Riehl and Verity in Elements of ∞-Category Theory (2022); Cisinski's Higher Categories and Homotopical Algebra (2019) and the synthetic approach of Cisinski, Cnossen, Nguyen and Walde; the theory of enriched ∞-categories of Gepner and Haugseng (2015); quasi-categories and Kan complexes in Mathlib, with the nerve of a category and the homotopy category of a quasi-category.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/AlgebraicTopology/Quasicategory`, `Mathlib/AlgebraicTopology/SimplicialSet` (`KanComplex.lean`), `Mathlib/AlgebraicTopology/ModelCategory`, `Mathlib/CategoryTheory/Bicategory`. Limits, adjunctions and stability for ∞-categories are not in Mathlib; they are stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
