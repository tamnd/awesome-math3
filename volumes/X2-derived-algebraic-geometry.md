# X2 Derived Algebraic Geometry

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X2

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [X1 Higher Categories](../volumes/X1-higher-categories.md), [G23 Stacks and Moduli](../volumes/G23-stacks-and-moduli.md).

Read next: [X4 Geometric Langlands](../volumes/X4-geometric-langlands.md).

## Why read it

Moduli spaces in algebraic geometry are often singular for no good reason, because an intersection is not transverse or an obstruction space is not zero. Derived algebraic geometry keeps the higher information that classical geometry throws away, so that these spaces become smooth in a derived sense, carry virtual classes and, in the case of Calabi-Yau targets, shifted symplectic forms.

**Milestone.** The theorem of Pantev, Toën, Vaquié and Vezzosi (2013): the derived moduli stack of perfect complexes on a Calabi-Yau variety of dimension $d$ carries a canonical $(2-d)$-shifted symplectic structure, and derived mapping stacks into a shifted symplectic target are shifted symplectic.

## Chapters in the plan

1 Simplicial commutative rings; 2 Derived schemes; 3 The cotangent complex; 4 Derived stacks and Lurie's representability theorem; 5 Deformation theory; 6 Virtual fundamental classes; 7 Shifted symplectic structures (Pantev, Toën, Vaquié, Vezzosi); 8 Quasi-coherent sheaves on stacks; 9 Ind-coherent sheaves; 10 Formal moduli problems and the Lurie-Pridham theorem; 11 Open directions: derived Donaldson-Thomas theory.

## Sources in the plan

Toën, Derived algebraic geometry, EMS Surveys in Mathematical Sciences (2014); Gaitsgory and Rozenblyum, A Study in Derived Algebraic Geometry (2017); Lurie, Spectral Algebraic Geometry (online).

### Recent research in the plan

Shifted symplectic structures (Pantev, Toën, Vaquié and Vezzosi, 2013) and the Darboux theorem for derived schemes with shifted symplectic structure of Brav, Bussi and Joyce (2019); shifted Poisson structures and their quantization (Calaque, Pantev, Toën, Vaquié and Vezzosi, 2017); the two volumes of Gaitsgory and Rozenblyum, A Study in Derived Algebraic Geometry (2017), which set up ind-coherent sheaves for the geometric Langlands program; Lurie's Spectral Algebraic Geometry; virtual classes for Calabi-Yau fourfolds by Oh and Thomas, and the theory of Donaldson-Thomas invariants of Calabi-Yau fourfolds; formal moduli problems and Koszul duality (Lurie; Pridham).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/AlgebraicGeometry`, `Mathlib/RingTheory/Kaehler`, `Mathlib/Algebra/Homology/DerivedCategory`, `Mathlib/AlgebraicTopology/SimplicialSet`. Derived schemes and derived stacks are not in Mathlib; the main theorems are stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
