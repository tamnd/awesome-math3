# G14 Cohomology of Schemes

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G14

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [G13 Schemes](../volumes/G13-schemes.md), [A10 Homological Algebra](../volumes/A10-homological-algebra.md).

Read next: [A12 Geometric Representation Theory](../volumes/A12-geometric-representation-theory.md), [A29 Noncommutative Projective Geometry](../volumes/A29-noncommutative-projective-geometry.md), [A32 Derived Categories](../volumes/A32-derived-categories.md), [G19 Étale Cohomology](../volumes/G19-etale-cohomology.md), [G22 Birational Geometry](../volumes/G22-birational-geometry.md), [G23 Stacks and Moduli](../volumes/G23-stacks-and-moduli.md), [G37 Hodge Theory](../volumes/G37-hodge-theory.md), [G39 Tropical Geometry](../volumes/G39-tropical-geometry.md), [T10 Abelian Varieties](../volumes/T10-abelian-varieties.md), [T22 Transcendence and Periods](../volumes/T22-transcendence-and-periods.md).

## Why read it

Cohomology measures how far local solutions are from gluing to global ones. On a projective variety it is finite, and its dimensions give the invariants of classical geometry: the genus, Riemann-Roch, intersection numbers. This volume computes them and proves the duality that links them.

**Milestone.** Serre duality on a projective Cohen-Macaulay scheme, with the Riemann-Roch theorems for curves and surfaces as its first uses.

## Chapters in the plan

1 Derived functor cohomology of sheaves; 2 Čech cohomology; 3 The cohomology of projective space; 4 Serre's finiteness and vanishing theorems; 5 Serre duality; 6 Riemann-Roch for curves; 7 Riemann-Roch for surfaces; 8 Cohomology and base change, semicontinuity; 9 Hilbert polynomials; 10 Algebraic de Rham cohomology and the Hodge-to-de Rham spectral sequence; 11 Chow groups and intersection theory.

## Sources in the plan

Hartshorne, Algebraic Geometry (1977), chapters 3 and 5; Vakil, The Rising Sea (online); Fulton, Intersection Theory (1984); The Stacks Project (online).

### Recent research in the plan

Prismatic cohomology (Bhatt and Scholze, 2022), which joins de Rham, crystalline and étale cohomology in mixed characteristic; its home is T14. Counterexamples to the Hochschild-Kostant-Rosenberg theorem in characteristic p (Antieau, Bhatt and Mathew, 2021). Sheaf cohomology on a site in Mathlib.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/CategoryTheory/Sites/SheafCohomology`, `Mathlib/Algebra/Homology`, `Mathlib/AlgebraicGeometry/Modules`. There is no Serre duality and no Riemann-Roch.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
