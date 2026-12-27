# X4 Geometric Langlands

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X4

Research. Status: planned. Size: 450 pages.

## Before and after

Read first: [X2 Derived Algebraic Geometry](../volumes/X2-derived-algebraic-geometry.md), [X3 The Langlands Program](../volumes/X3-langlands-program.md), [A12 Geometric Representation Theory](../volumes/A12-geometric-representation-theory.md).

## Why read it

Over a complex curve the Langlands correspondence becomes an equivalence of categories: sheaves on the moduli of bundles on one side, sheaves on the moduli of local systems for the dual group on the other. It was proved in 2024, and the proof is a case study in what higher categories and derived geometry can do.

**Milestone.** The proof of the geometric Langlands conjecture in 2024 by Gaitsgory, Raskin and their coauthors: for a smooth projective curve over a field of characteristic 0 and a reductive group $G$, the category of D-modules on $\mathrm{Bun}_G$ is equivalent to the category of ind-coherent sheaves with nilpotent singular support on the stack of de Rham local systems for the dual group.

## Chapters in the plan

1 The stack $\mathrm{Bun}_G$ and Hecke operators; 2 Geometric class field theory; 3 Local systems and Hecke eigensheaves; 4 Geometric Satake revisited; 5 Opers, the Hitchin system and the Beilinson-Drinfeld construction; 6 The categorical conjecture and the role of nilpotent singular support (Arinkin-Gaitsgory); 7 The proof of 2024: the structure of the argument; 8 Betti and restricted variants, and the link to function fields; 9 Relation with mirror symmetry and four-dimensional gauge theory (Kapustin-Witten); 10 Relative Langlands duality; 11 Open directions.

## Sources in the plan

Frenkel, Lectures on the Langlands program and conformal field theory (2007); Gaitsgory and Rozenblyum, A Study in Derived Algebraic Geometry (2017); Arinkin and Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture, Selecta Math. (2015).

### Recent research in the plan

The formulation of the conjecture with nilpotent singular support by Arinkin and Gaitsgory (2015); the restricted variant and its trace formula by Arinkin, Gaitsgory, Kazhdan, Raskin, Rozenblyum and Varshavsky; the series of five papers (2024) by Gaitsgory and Raskin with Arinkin, Beraldo, Campbell, Chen, Faergeman, Lin and Rozenblyum that proves the de Rham conjecture; the Breakthrough Prize to Gaitsgory (2025); relative Langlands duality of Ben-Zvi, Sakellaridis and Venkatesh (2024 preprint); the link to $\mathcal{N} = 4$ gauge theory of Kapustin and Witten (2007).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: `Mathlib/AlgebraicGeometry` has schemes but not stacks, D-modules or ind-coherent sheaves. The milestone is stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
