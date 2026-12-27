# F10 Topos Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/F10-topos-theory.md).

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F10

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [F2 Logic](../volumes/F2-logic.md), [F6 Category Theory](../volumes/F6-category-theory.md).

Read next: [F23 Univalent Foundations](../volumes/F23-univalent-foundations.md).

## Why read it

A topos is a universe of sets that vary, over a space, a site or a logical theory. Sheaf theory in geometry and forcing in logic turn out to be one construction, and each topos has an internal logic in which you can reason as with sets. This volume is the base of F23 and of condensed mathematics (X6).

**Milestone.** Every geometric theory has a classifying topos; as the first use, Cohen's independence of the continuum hypothesis as a fact about a topos of sheaves.

## Start here

The books that most chapters of this volume cite.

- [Theories, Sites, Toposes](https://doi.org/10.1093/oso/9780198758914.001.0001) - Olivia Caramello, 2018, book, Oxford University Press. Shows how one classifying topos can have many sites, and uses this to move results between different theories of the same topos.
- [Higher Topos Theory](https://doi.org/10.1515/9781400830558) - Jacob Lurie, 2009, book, Princeton University Press. Builds the theory of infinity-categories with quasicategories and defines infinity-toposes, which F10 meets as the higher form of a Grothendieck topos.
- [Sketches of an Elephant: A Topos Theory Compendium](https://doi.org/10.1093/oso/9780198515982.001.0001) - Peter T. Johnstone, 2002, book, Oxford University Press. A compendium in several volumes that treats toposes from the sides of categories, geometry and logic, with classifying toposes and geometric morphisms.

## Chapters in the plan

1 Presheaf categories as universes of varying sets; 2 Grothendieck topologies and sites; 3 Sheaves on a site and sheafification; 4 Giraud's theorem; 5 Elementary toposes and the subobject classifier; 6 Internal logic and Kripke-Joyal semantics; 7 Geometric morphisms and points; 8 Lawvere-Tierney topologies; 9 Forcing as sheaves: Cohen's topos; 10 Geometric theories and classifying toposes; 11 Realizability and the effective topos; 12 Toposes in Mathlib.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Sketches of an Elephant: A Topos Theory Compendium](https://doi.org/10.1093/oso/9780198515982.001.0001) - Peter T. Johnstone, 2002, book, Oxford University Press. A compendium in several volumes that treats toposes from the sides of categories, geometry and logic, with classifying toposes and geometric morphisms.
- [Higher Topos Theory](https://doi.org/10.1515/9781400830558) - Jacob Lurie, 2009, book, Princeton University Press. Builds the theory of infinity-categories with quasicategories and defines infinity-toposes, which F10 meets as the higher form of a Grothendieck topos.
- [Theories, Sites, Toposes](https://doi.org/10.1093/oso/9780198758914.001.0001) - Olivia Caramello, 2018, book, Oxford University Press. Shows how one classifying topos can have many sites, and uses this to move results between different theories of the same topos.
- [Pyknotic objects, I. Basic notions](https://arxiv.org/abs/1904.09966) - Clark Barwick and Peter Haine, 2019, preprint (free). Defines pyknotic sets as sheaves on a site of compact spaces, a variant of the condensed sets of Clausen and Scholze, and gives their first properties.

## Sources in the plan

Mac Lane and Moerdijk, Sheaves in Geometry and Logic (1992); Johnstone, Sketches of an Elephant (2002); Caramello, Theories, Sites, Toposes (2017).

### Recent research in the plan

Lurie's higher topos theory (2009) and its use across algebraic geometry and topology; Shulman's theorem that every (∞,1)-topos models homotopy type theory with univalent universes (2019); condensed sets (Clausen and Scholze, 2019) and pyknotic sets (Barwick and Haine, 2019), which use sheaves on a site of profinite sets in place of topological spaces; Caramello's program of toposes as bridges between theories (2017); the definition of the subobject classifier of a category of sheaves in Mathlib (2026).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/CategoryTheory/Sites` (sites, sheaves, sheafification, `Point`), `Mathlib/CategoryTheory/Topos/Sheaf.lean` (the subobject classifier of a category of sheaves), `Mathlib/CategoryTheory/Subobject/Classifier`, `Mathlib/CategoryTheory/Closed`, `Mathlib/Order/Heyting`. Classifying toposes and realizability are not in Mathlib.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
