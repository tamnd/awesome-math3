# G27 Dimension and Continua

This page in Vietnamese: [Tiếng Việt](../vi/volumes/G27-dimension-and-continua.md).

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G27

Graduate. Status: planned. Size: 350 pages.

## Before and after

Read first: [G5 Algebraic Topology](../volumes/G5-algebraic-topology.md).

Read next: [G43 Set-Theoretic Topology](../volumes/G43-set-theoretic-topology.md).

## Why read it

Peano's curve fills a square, so what does dimension mean? This volume gives three answers, shows that they agree for separable metric spaces, and proves that R^n has dimension n. Then it opens the strange compact spaces that topology has found: the pseudo-arc, the Hilbert cube and the spaces built from them.

**Milestone.** The Menger-Nöbeling theorem: every compact metric space of dimension n embeds in R^{2n+1}.

## Start here

The books that most chapters of this volume cite.

- **The Infinite-Dimensional Topology of Function Spaces** - Jan van Mill, 2001, book, North-Holland. A graduate text with chapters on combinatorial topology, dimension theory, ANR theory, infinite-dimensional topology and function spaces, the material of chapters 9 and 12 of the volume.
- **Theory of Dimensions, Finite and Infinite** - Ryszard Engelking, 1995, book, Heldermann. A reference on dimension theory, with the covering and inductive dimensions of separable metric spaces and of general spaces, and the theory of infinite-dimensional spaces.
- **Continuum Theory: An Introduction** - Sam B. Nadler, Jr., 1992, book, Marcel Dekker. An introduction to continuum theory, the study of compact connected metric spaces, for the chapters on continua of the volume.
- [Dimension Theory](https://doi.org/10.1515/9781400875665) - Witold Hurewicz and Henry Wallman, 1941, book, Princeton University Press. The classical text on the dimension of separable metric spaces, with the dimension of Euclidean spaces, the covering and imbedding theorems, mappings into spheres and homology and dimension.

## Chapters in the plan

1 Peano curves and the invariance of domain; 2 Paracompact spaces and Stone's theorem; 3 The Stone-Čech compactification; 4 Covering dimension; 5 The inductive dimensions and where they agree; 6 R^n has dimension n; 7 The Menger-Nöbeling theorem; 8 Cohomological dimension; 9 Absolute retracts and absolute neighbourhood retracts; 10 Continua, indecomposable continua and the pseudo-arc; 11 Homogeneous continua; 12 The Hilbert cube and the theorems of Anderson and Toruńczyk.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Dimension Theory](https://doi.org/10.1515/9781400875665) - Witold Hurewicz and Henry Wallman, 1941, book, Princeton University Press. The classical text on the dimension of separable metric spaces, with the dimension of Euclidean spaces, the covering and imbedding theorems, mappings into spheres and homology and dimension.
- **Continuum Theory: An Introduction** - Sam B. Nadler, Jr., 1992, book, Marcel Dekker. An introduction to continuum theory, the study of compact connected metric spaces, for the chapters on continua of the volume.
- **Theory of Dimensions, Finite and Infinite** - Ryszard Engelking, 1995, book, Heldermann. A reference on dimension theory, with the covering and inductive dimensions of separable metric spaces and of general spaces, and the theory of infinite-dimensional spaces.
- **The Infinite-Dimensional Topology of Function Spaces** - Jan van Mill, 2001, book, North-Holland. A graduate text with chapters on combinatorial topology, dimension theory, ANR theory, infinite-dimensional topology and function spaces, the material of chapters 9 and 12 of the volume.

## Sources in the plan

Engelking, Theory of Dimensions, Finite and Infinite (1995); Hurewicz and Wallman, Dimension Theory (1941); Nadler, Continuum Theory (1992); van Mill, The Infinite-Dimensional Topology of Function Spaces (2001).

### Recent research in the plan

The classification of homogeneous plane continua: the point, the circle, the pseudo-arc and the circle of pseudo-arcs (Hoehn and Oversteegen, 2016). The Hilbert-Smith conjecture for 3-manifolds (Pardon, 2013). As of December 2026 no refereed proof is known of the Hilbert-Smith conjecture in dimension 4 and above; a preprint of OpenAI of September 2026 claims one (`openai2026ab`). A compact space whose cohomological dimension differs from its covering dimension (Dranishnikov, 1988) and the later theory of extension dimension.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Topology/Compactification/StoneCech.lean`, `Mathlib/Topology/InductiveDimension`, `Mathlib/Topology/SmallInductiveDimension.lean`, `Mathlib/Topology/PartitionOfUnity.lean`, `Mathlib/Topology/Instances/CantorSet.lean`. There is no covering dimension theory and no continuum theory.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
