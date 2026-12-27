# G10 Homotopy Theory

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G10

Graduate. Status: planned. Size: 450 pages.

## Before and after

Read first: [G5 Algebraic Topology](../volumes/G5-algebraic-topology.md), [A10 Homological Algebra](../volumes/A10-homological-algebra.md).

Read next: [F23 Univalent Foundations](../volumes/F23-univalent-foundations.md), [A13 Algebraic K-Theory](../volumes/A13-algebraic-k-theory.md), [G28 Surgery Theory](../volumes/G28-surgery-theory.md), [G34 Homotopy Groups of Spheres](../volumes/G34-homotopy-groups-of-spheres.md), [X1 Higher Categories](../volumes/X1-higher-categories.md).

## Why read it

The homotopy groups of spheres are easy to define and hard to compute. This volume gives you the machines that compute them: fibrations, spectral sequences, cohomology operations and spectra. You will compute the first stems yourself.

**Milestone.** Serre's theorem: the homotopy groups of spheres are finite, except π_n(S^n) and π_{4k-1}(S^{2k}), which are a finite group plus one copy of Z.

## Chapters in the plan

1 Higher homotopy groups; 2 Fibrations and the long exact sequence; 3 The Whitehead and Hurewicz theorems; 4 Eilenberg-MacLane spaces and the representability of cohomology; 5 Postnikov towers; 6 The Serre spectral sequence; 7 Steenrod squares and cohomology operations; 8 First computations of homotopy groups of spheres; 9 Simplicial sets, Kan complexes and model categories; 10 Spectra and the stable homotopy category; 11 The Adams spectral sequence.

## Sources in the plan

Hatcher, Algebraic Topology (2002), chapter 4; May, A Concise Course in Algebraic Topology (1999); May and Ponto, More Concise Algebraic Topology (2012); Mosher and Tangora, Cohomology Operations and Applications in Homotopy Theory (1968).

### Recent research in the plan

The stable stems through dimension 90 at the prime 2, computed with the Adams spectral sequence, computer calculation and C-motivic homotopy theory (Isaksen, Wang and Xu, 2023); G34 treats them. Spectra recast as a stable ∞-category in Lurie's Higher Algebra, with its home on shelf X (X1). Simplicial sets, Kan complexes, model categories and quasi-categories in Mathlib.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Topology/Homotopy/HomotopyGroup.lean`, `Mathlib/AlgebraicTopology/SimplicialSet` (`KanComplex.lean`), `Mathlib/AlgebraicTopology/ModelCategory`, `Mathlib/AlgebraicTopology/Quasicategory`, `Mathlib/Algebra/Homology/SpectralSequence`. There is no Serre spectral sequence and no Steenrod algebra.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
