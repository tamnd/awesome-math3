# C30 Topological Data Analysis

This page in Vietnamese: [Tiếng Việt](../vi/volumes/C30-topological-data-analysis.md).

[Awesome Math 3.0](../README.md) / [Computation and applications](../shelves/C-computation-and-applications.md) / C30

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [G5 Algebraic Topology](../volumes/G5-algebraic-topology.md), [C5 Data Analysis](../volumes/C5-data-analysis.md), [P3 Probability Theory](../volumes/P3-probability-theory.md).

## Why read it

Data often have shape, such as loops, voids and branches, that statistics of points do not see. Persistent homology measures this shape at every scale at once, and its stability theorems make it a tool that is safe to apply to noisy data.

**Milestone.** The isometry theorem: the interleaving distance between persistence modules equals the bottleneck distance between their barcodes.

## Start here

The books that most chapters of this volume cite.

- [Computational Topology for Data Analysis](https://www.cs.purdue.edu/homes/tamaldey/book/CTDAbook/CTDAbook.html) - Tamal Krishna Dey and Yusu Wang, 2022, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/9781009099950). A text on persistent homology and its algorithms, with zigzag and multiparameter persistence, Reeb graphs, Mapper, discrete Morse theory and graph data; the authors give a free pre-publication copy.
- [The Structure and Stability of Persistence Modules](https://doi.org/10.1007/978-3-319-42545-0) - Frédéric Chazal, Vin de Silva and others, 2016, book (free), Springer. A short book on persistence modules over the real line, with measures on rectangles, decomposition into intervals and a full proof that interleaving distance equals bottleneck distance, the milestone of the volume.
- [Persistence Theory: From Quiver Representations to Data Analysis](https://doi.org/10.1090/surv/209) - Steve Oudot, 2015, book, American Mathematical Society. A monograph that derives barcodes from quiver representations, proves the isometry theorem, and treats zigzag persistence and the use of persistence for data analysis.
- [Computational Topology: An Introduction](https://doi.org/10.1090/mbk/069) - Herbert Edelsbrunner and John Harer, 2010, book, American Mathematical Society. A course text on complexes, homology, Morse functions and persistent homology, with the persistence algorithm and the stability of persistence diagrams.

## Chapters in the plan

1 The shape of point clouds; 2 Čech, Rips, Delaunay and alpha complexes, and the nerve theorem; 3 Homology by matrix reduction; 4 Persistence modules and the structure theorem; 5 Computing persistence: clearing, cohomology and Ripser; 6 Stability and the isometry theorem; 7 Zigzag persistence and quiver representations; 8 Statistics on barcodes; 9 Vectorizations and kernels; 10 Mapper and Reeb graphs; 11 Random complexes; 12 Multiparameter persistence.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [The Structure and Stability of Persistence Modules](https://doi.org/10.1007/978-3-319-42545-0) - Frédéric Chazal, Vin de Silva and others, 2016, book (free), Springer. A short book on persistence modules over the real line, with measures on rectangles, decomposition into intervals and a full proof that interleaving distance equals bottleneck distance, the milestone of the volume.
- [Computational Topology for Data Analysis](https://www.cs.purdue.edu/homes/tamaldey/book/CTDAbook/CTDAbook.html) - Tamal Krishna Dey and Yusu Wang, 2022, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/9781009099950). A text on persistent homology and its algorithms, with zigzag and multiparameter persistence, Reeb graphs, Mapper, discrete Morse theory and graph data; the authors give a free pre-publication copy.
- [Computational Topology: An Introduction](https://doi.org/10.1090/mbk/069) - Herbert Edelsbrunner and John Harer, 2010, book, American Mathematical Society. A course text on complexes, homology, Morse functions and persistent homology, with the persistence algorithm and the stability of persistence diagrams.
- [Persistence Theory: From Quiver Representations to Data Analysis](https://doi.org/10.1090/surv/209) - Steve Oudot, 2015, book, American Mathematical Society. A monograph that derives barcodes from quiver representations, proves the isometry theorem, and treats zigzag persistence and the use of persistence for data analysis.
- [Stability of Persistence Diagrams](https://doi.org/10.1007/s00454-006-1276-5) - David Cohen-Steiner, Herbert Edelsbrunner and others, 2007, article, Discrete & Computational Geometry. Proves that the persistence diagrams of two tame functions differ in bottleneck distance by at most the sup-norm distance of the functions.

## Sources in the plan

Edelsbrunner and Harer, *Computational Topology* (2010); Oudot, *Persistence Theory: From Quiver Representations to Data Analysis* (2015); Chazal, de Silva, Glisse and Oudot, *The Structure and Stability of Persistence Modules* (2016); Dey and Wang, *Computational Topology for Data Analysis* (2022).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Herbert Edelsbrunner** - Volumes: [C30](../volumes/C30-topological-data-analysis.md). Cited works: 2.
- **John Harer** - Volumes: [C30](../volumes/C30-topological-data-analysis.md). Cited works: 2.
- **Steve Oudot** - Volumes: [C30](../volumes/C30-topological-data-analysis.md). Cited works: 2.

### Recent research in the plan

Cohen-Steiner, Edelsbrunner and Harer (2007) proved the stability theorem, and Chazal, Cohen-Steiner, Glisse, Guibas and Oudot (2009) proved it for interleavings. Lesnick (2015) proved the isometry theorem for multiparameter modules, and Bauer and Lesnick (2015) gave a proof by induced matchings. Bauer (2021) built Ripser. Bubenik (2015) gave a vectorization of barcodes for statistics, and Fasy, Lecci, Rinaldo, Wasserman, Balakrishnan and Singh (2014) gave confidence sets. Singh, Mémoli and Carlsson (2007) introduced Mapper. Kahle and others found the homology of random complexes, and Hiraoka, Shirai and Trinh found limit theorems for persistence diagrams. Carlsson, Ishkhanov, de Silva and Zomorodian (2008) found a Klein bottle in natural images, and Gardner et al. (2022) found a torus in grid cell activity. Mischaikow and Nanda (2013) used discrete Morse theory to speed up computation. Signed barcodes are a new invariant for multiparameter persistence.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/AlgebraicTopology/SingularHomology`, `Mathlib/Analysis/Convex/SimplicialComplex`; no persistent homology.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
