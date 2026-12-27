# G11 Characteristic Classes

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G11

Graduate. Status: planned. Size: 400 pages.

## Before and after

Read first: [G8 Riemannian Geometry](../volumes/G8-riemannian-geometry.md).

Read next: [N28 Index Theory](../volumes/N28-index-theory.md), [G15 Complex Geometry](../volumes/G15-complex-geometry.md), [G21 Gauge Theory](../volumes/G21-gauge-theory.md), [G28 Surgery Theory](../volumes/G28-surgery-theory.md), [G34 Homotopy Groups of Spheres](../volumes/G34-homotopy-groups-of-spheres.md), [C16 Quantum Field Theory](../volumes/C16-quantum-field-theory.md), [X10 Chromatic Homotopy Theory](../volumes/X10-chromatic-homotopy-theory.md).

## Why read it

Can you comb the hair on a sphere, or embed the real projective plane in R^3? Characteristic classes answer such questions: they are cohomology classes that measure how a vector bundle twists. This volume builds them in topology and in differential geometry, and you will use them to prove the signature theorem.

**Milestone.** The Hirzebruch signature theorem: the signature of a closed oriented 4k-manifold is its L-genus, a polynomial in its Pontryagin classes.

## Chapters in the plan

1 Vector bundles and classifying spaces; 2 Stiefel-Whitney classes; 3 The Thom isomorphism and the Euler class; 4 Chern classes; 5 Pontryagin classes; 6 Chern-Weil theory and the Gauss-Bonnet-Chern theorem; 7 Cobordism rings and Thom's theorem; 8 Topological K-theory; 9 Bott periodicity; 10 The Hirzebruch signature theorem; 11 The statement of the Atiyah-Singer index theorem.

## Sources in the plan

Milnor and Stasheff, Characteristic Classes (1974); Bott and Tu, Differential Forms in Algebraic Topology (1982); Atiyah, K-Theory (1967); Hatcher, Vector Bundles and K-Theory (online).

### Recent research in the plan

An improvement of Furuta's 10/8 inequality for spin 4-manifolds, by equivariant stable homotopy theory (Hopkins, Lin, Shi and Xu). The classification of invertible topological phases of matter by bordism groups (Freed and Hopkins, 2021). Fibre bundles and vector bundles are in Mathlib; characteristic classes are not yet.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Topology/FiberBundle`, `Mathlib/Topology/VectorBundle`, `Mathlib/Geometry/Manifold/VectorBundle`. Little support beyond the bundles themselves.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
