# G14 Cohomology of Schemes

This page in Vietnamese: [Tiếng Việt](../vi/volumes/G14-cohomology-of-schemes.md).

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G14

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [G13 Schemes](../volumes/G13-schemes.md), [A10 Homological Algebra](../volumes/A10-homological-algebra.md).

Read next: [A12 Geometric Representation Theory](../volumes/A12-geometric-representation-theory.md), [A29 Noncommutative Projective Geometry](../volumes/A29-noncommutative-projective-geometry.md), [A32 Derived Categories](../volumes/A32-derived-categories.md), [G19 Étale Cohomology](../volumes/G19-etale-cohomology.md), [G22 Birational Geometry](../volumes/G22-birational-geometry.md), [G23 Stacks and Moduli](../volumes/G23-stacks-and-moduli.md), [G37 Hodge Theory](../volumes/G37-hodge-theory.md), [G39 Tropical Geometry](../volumes/G39-tropical-geometry.md), [T10 Abelian Varieties](../volumes/T10-abelian-varieties.md), [T22 Transcendence and Periods](../volumes/T22-transcendence-and-periods.md).

## Why read it

Cohomology measures how far local solutions are from gluing to global ones. On a projective variety it is finite, and its dimensions give the invariants of classical geometry: the genus, Riemann-Roch, intersection numbers. This volume computes them and proves the duality that links them.

**Milestone.** Serre duality on a projective Cohen-Macaulay scheme, with the Riemann-Roch theorems for curves and surfaces as its first uses.

## Start here

The books that most chapters of this volume cite.

- [Intersection Theory](https://doi.org/10.1007/978-3-662-02421-8) - William Fulton, 1984, book, Springer Berlin Heidelberg. A text on Chow groups, Chern classes and intersection products, which gives the reader the cycle theory of chapter 11 of G14 and the intersection numbers that G38 counts with.

## Chapters in the plan

1 Derived functor cohomology of sheaves; 2 Čech cohomology; 3 The cohomology of projective space; 4 Serre's finiteness and vanishing theorems; 5 Serre duality; 6 Riemann-Roch for curves; 7 Riemann-Roch for surfaces; 8 Cohomology and base change, semicontinuity; 9 Hilbert polynomials; 10 Algebraic de Rham cohomology and the Hodge-to-de Rham spectral sequence; 11 Chow groups and intersection theory.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Intersection Theory](https://doi.org/10.1007/978-3-662-02421-8) - William Fulton, 1984, book, Springer Berlin Heidelberg. A text on Chow groups, Chern classes and intersection products, which gives the reader the cycle theory of chapter 11 of G14 and the intersection numbers that G38 counts with.
- [Counterexamples to Hochschild-Kostant-Rosenberg in characteristic p](https://arxiv.org/abs/1909.11437) - Benjamin Antieau, Bhargav Bhatt and others, 2021, article (free), Forum of Mathematics, Sigma. [doi](https://doi.org/10.1017/fms.2021.20). Gives smooth varieties in characteristic p whose Hochschild homology and de Rham complex do not split as the HKR theorem predicts, a test case for the algebraic de Rham cohomology of chapter 10.
- [Prisms and prismatic cohomology](https://doi.org/10.4007/annals.2022.196.3.5) - Bhargav Bhatt and Peter Scholze, 2022, article, Annals of Mathematics. Defines prisms and prismatic cohomology, a p-adic cohomology that specializes to the crystalline, de Rham and étale theories.

## Sources in the plan

Hartshorne, Algebraic Geometry (1977), chapters 3 and 5; Vakil, The Rising Sea (online); Fulton, Intersection Theory (1984); The Stacks Project (online).

## Courses

- [18.726 Algebraic Geometry](https://ocw.mit.edu/courses/18-726-algebraic-geometry-spring-2009/) - MIT OpenCourseWare, Kiran Kedlaya, Spring 2009, notes, problems (free). Lecture notes and problem sets on schemes, quasicoherent sheaves and their cohomology.

## People

The people whose works this volume cites most, and the people chosen for it.

- **Bhargav Bhatt** - Volumes: [A27](../volumes/A27-homological-conjectures.md), [A33](../volumes/A33-trace-methods.md), [G14](../volumes/G14-cohomology-of-schemes.md), [T14](../volumes/T14-p-adic-hodge-theory.md). Cited works: 4.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Prisms and prismatic cohomology](https://doi.org/10.4007/annals.2022.196.3.5) - Bhargav Bhatt and Peter Scholze, 2022, article, Annals of Mathematics. Defines prisms and prismatic cohomology, a p-adic cohomology that specializes to the crystalline, de Rham and étale theories.
- [Counterexamples to Hochschild-Kostant-Rosenberg in characteristic p](https://arxiv.org/abs/1909.11437) - Benjamin Antieau, Bhargav Bhatt and others, 2021, article (free), Forum of Mathematics, Sigma. [doi](https://doi.org/10.1017/fms.2021.20). Gives smooth varieties in characteristic p whose Hochschild homology and de Rham complex do not split as the HKR theorem predicts, a test case for the algebraic de Rham cohomology of chapter 10.

### Recent research in the plan

Prismatic cohomology (Bhatt and Scholze, 2022), which joins de Rham, crystalline and étale cohomology in mixed characteristic; its home is T14. Counterexamples to the Hochschild-Kostant-Rosenberg theorem in characteristic p (Antieau, Bhatt and Mathew, 2021). Sheaf cohomology on a site in Mathlib.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/CategoryTheory/Sites/SheafCohomology`, `Mathlib/Algebra/Homology`, `Mathlib/AlgebraicGeometry/Modules`. There is no Serre duality and no Riemann-Roch.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
