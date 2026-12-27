# X2 Derived Algebraic Geometry

This page in Vietnamese: [Tiếng Việt](../vi/volumes/X2-derived-algebraic-geometry.md).

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X2

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [X1 Higher Categories](../volumes/X1-higher-categories.md), [G23 Stacks and Moduli](../volumes/G23-stacks-and-moduli.md).

Read next: [X4 Geometric Langlands](../volumes/X4-geometric-langlands.md).

## Why read it

Moduli spaces in algebraic geometry are often singular for no good reason, because an intersection is not transverse or an obstruction space is not zero. Derived algebraic geometry keeps the higher information that classical geometry throws away, so that these spaces become smooth in a derived sense, carry virtual classes and, in the case of Calabi-Yau targets, shifted symplectic forms.

**Milestone.** The theorem of Pantev, Toën, Vaquié and Vezzosi (2013): the derived moduli stack of perfect complexes on a Calabi-Yau variety of dimension $d$ carries a canonical $(2-d)$-shifted symplectic structure, and derived mapping stacks into a shifted symplectic target are shifted symplectic.

## Start here

The books that most chapters of this volume cite.

- [A Study in Derived Algebraic Geometry](https://doi.org/10.1090/surv/221.1) - Dennis Gaitsgory and Nick Rozenblyum, 2017, book, American Mathematical Society. Two volumes that set up ind-coherent sheaves, correspondences, formal moduli problems and Lie theory in derived geometry, which X2 uses in chapters 8 to 10 and X4 uses as the foundation for the categorical conjecture.

## Chapters in the plan

1 Simplicial commutative rings; 2 Derived schemes; 3 The cotangent complex; 4 Derived stacks and Lurie's representability theorem; 5 Deformation theory; 6 Virtual fundamental classes; 7 Shifted symplectic structures (Pantev, Toën, Vaquié, Vezzosi); 8 Quasi-coherent sheaves on stacks; 9 Ind-coherent sheaves; 10 Formal moduli problems and the Lurie-Pridham theorem; 11 Open directions: derived Donaldson-Thomas theory.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [A Study in Derived Algebraic Geometry](https://doi.org/10.1090/surv/221.1) - Dennis Gaitsgory and Nick Rozenblyum, 2017, book, American Mathematical Society. Two volumes that set up ind-coherent sheaves, correspondences, formal moduli problems and Lie theory in derived geometry, which X2 uses in chapters 8 to 10 and X4 uses as the foundation for the categorical conjecture.
- [Shifted symplectic structures](https://arxiv.org/abs/1111.3209) - Tony Pantev, Bertrand Toën and others, 2013, article (free), Publications mathématiques de l'IHÉS. [doi](https://doi.org/10.1007/s10240-013-0054-1). Defines shifted symplectic structures on derived stacks and proves that the moduli of perfect complexes on a Calabi-Yau variety carries one, which is the milestone of the volume and the subject of chapter 7.
- [Derived algebraic geometry](https://arxiv.org/abs/1401.1044) - Bertrand Toën, 2014, article (free), EMS Surveys in Mathematical Sciences. [doi](https://doi.org/10.4171/EMSS/4). A survey of the general notions and results of derived algebraic geometry, with a view to deformation quantization and shifted symplectic structures, which gives an overview of chapters 1 to 7.
- [Spectral Algebraic Geometry](https://www.math.ias.edu/~lurie/papers/SAG-rootfile.pdf) - Jacob Lurie, 2018, lecture notes (free). An online book, dated February 2018, that builds spectral schemes and Deligne-Mumford stacks, quasi-coherent sheaves, proper morphisms, formal geometry and formal moduli problems over E-infinity rings.

## Sources in the plan

Toën, Derived algebraic geometry, EMS Surveys in Mathematical Sciences (2014); Gaitsgory and Rozenblyum, A Study in Derived Algebraic Geometry (2017); Lurie, Spectral Algebraic Geometry (online).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Bertrand Toën** - Volumes: [X2](../volumes/X2-derived-algebraic-geometry.md). Cited works: 2.

### Recent research in the plan

Shifted symplectic structures (Pantev, Toën, Vaquié and Vezzosi, 2013) and the Darboux theorem for derived schemes with shifted symplectic structure of Brav, Bussi and Joyce (2019); shifted Poisson structures and their quantization (Calaque, Pantev, Toën, Vaquié and Vezzosi, 2017); the two volumes of Gaitsgory and Rozenblyum, A Study in Derived Algebraic Geometry (2017), which set up ind-coherent sheaves for the geometric Langlands program; Lurie's Spectral Algebraic Geometry; virtual classes for Calabi-Yau fourfolds by Oh and Thomas, and the theory of Donaldson-Thomas invariants of Calabi-Yau fourfolds; formal moduli problems and Koszul duality (Lurie; Pridham).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/AlgebraicGeometry`, `Mathlib/RingTheory/Kaehler`, `Mathlib/Algebra/Homology/DerivedCategory`, `Mathlib/AlgebraicTopology/SimplicialSet`. Derived schemes and derived stacks are not in Mathlib; the main theorems are stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
