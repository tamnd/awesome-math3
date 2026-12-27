# G29 Singularities

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G29

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [G7 Algebraic Varieties](../volumes/G7-algebraic-varieties.md), [G9 Differential Topology](../volumes/G9-differential-topology.md), [N15 Several Complex Variables](../volumes/N15-several-complex-variables.md).

## Why read it

What does a smooth map or a variety look like at its worst points? This volume teaches you to classify singular points up to a change of coordinates and to read their topology from the Milnor fibration. You will see the same list, A, D and E, appear in analysis, geometry and Lie theory.

**Milestone.** Arnold's classification of the simple singularities of functions: up to a change of coordinates, they are A_k, D_k, E_6, E_7 and E_8.

## Chapters in the plan

1 The Morse lemma; 2 Germs and the Malgrange preparation theorem; 3 Finite determinacy; 4 Stable maps (Mather); 5 Thom's elementary catastrophes; 6 Versal deformations; 7 The Milnor number; 8 The Milnor fibration; 9 Picard-Lefschetz theory and vanishing cycles; 10 Plane curve singularities: Puiseux series and the links of torus knots; 11 Brieskorn spheres; 12 Resolution of singularities in characteristic zero (Hironaka), in outline; 13 The simple singularities: A, D and E, Du Val surfaces and the McKay correspondence.

## Sources in the plan

Arnold, Gusein-Zade and Varchenko, Singularities of Differentiable Maps I (1985); Milnor, Singular Points of Complex Hypersurfaces (1968); Golubitsky and Guillemin, Stable Mappings and Their Singularities (1973); Wall, Singular Points of Plane Curves (2004); Kollár, Lectures on Resolution of Singularities (2007).

### Recent research in the plan

Resolution of singularities by weighted blow-ups (Abramovich, Temkin and Włodarczyk). Resolution of threefolds in positive characteristic (Cossart and Piltant). Reeb orbits and the minimal discrepancy of an isolated singularity (McLean, 2016), a link from symplectic topology to the minimal model program. Open: resolution of singularities in positive characteristic in dimension 4 and above. Zariski asked whether the multiplicity of a hypersurface singularity is a topological invariant. As of December 2026 no refereed answer is known; a preprint of OpenAI of September 2026 claims a counterexample.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Analysis/Calculus/Taylor.lean`, `Mathlib/Analysis/Calculus/Implicit.lean`. Little support: there is no Morse lemma.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
