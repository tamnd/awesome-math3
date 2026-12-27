# X15 Vertex Algebras and Moonshine

[Awesome Math 3.0](../README.md) / [Frontiers](../shelves/X-frontiers.md) / X15

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [T7 Modular Forms](../volumes/T7-modular-forms.md), [A8 Representations of Finite Groups](../volumes/A8-representations-of-finite-groups.md), [C16 Quantum Field Theory](../volumes/C16-quantum-field-theory.md).

## Why read it

The coefficient 196884 of the $j$-function is one more than the dimension of the smallest representation of the Monster group. Explaining this coincidence took a new algebraic structure from string theory, the vertex algebra, and the explanation joins finite groups, modular forms and conformal field theory. New moonshines, for the Mathieu groups and beyond, are still open.

**Milestone.** Borcherds's proof of the monstrous moonshine conjecture of Conway and Norton (1992): for each element $g$ of the Monster, the graded trace of $g$ on the moonshine module of Frenkel, Lepowsky and Meurman is the Hauptmodul of a genus zero group.

## Chapters in the plan

1 The $j$-function and McKay's observation; 2 The Monster and the Leech lattice; 3 Vertex operator algebras: axioms and first examples; 4 Lattice vertex algebras; 5 The moonshine module of Frenkel, Lepowsky and Meurman; 6 Generalized Kac-Moody algebras and the Monster Lie algebra; 7 Borcherds's proof of the Conway-Norton conjecture; 8 Modular invariance of characters (Zhu); 9 Holomorphic vertex algebras of central charge 24 and Schellekens' list; 10 Mathieu moonshine and the elliptic genus of K3 surfaces; 11 Umbral moonshine and mock modular forms; 12 Open problems: the uniqueness of the moonshine module.

## Sources in the plan

Frenkel, Lepowsky and Meurman, Vertex Operator Algebras and the Monster (1988); Gannon, Moonshine beyond the Monster (2006); Kac, Vertex Algebras for Beginners (1998).

### Recent research in the plan

The observation of Eguchi, Ooguri and Tachikawa that the elliptic genus of K3 surfaces decomposes into representations of the Mathieu group $M_{24}$ (2011) and Gannon's proof of the existence of the modules (2016); umbral moonshine (Cheng, Duncan and Harvey, 2014) and its proof by Duncan, Griffin and Ono (2015); the classification of holomorphic vertex operator algebras of central charge 24 with nonzero weight-one space, completed through the work of van Ekeren, Möller, Scheithauer, Lam, Shimakura and others; the uniqueness of the moonshine module, open.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Algebra/Vertex` (`VertexOperator.lean`, `HVertexOperator.lean`), `Mathlib/Algebra/Lie`, `Mathlib/NumberTheory/ModularForms`. Vertex operator algebras in full and the Monster are not in Mathlib; the milestone is stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
