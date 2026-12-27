# A33 Trace Methods

This page in Vietnamese: [Tiếng Việt](../vi/volumes/A33-trace-methods.md).

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A33

Research. Status: planned. Size: 400 pages.

## Before and after

Read first: [A13 Algebraic K-Theory](../volumes/A13-algebraic-k-theory.md), [X1 Higher Categories](../volumes/X1-higher-categories.md).

## Why read it

Algebraic K-theory is hard to compute. The cyclotomic trace maps it to topological cyclic homology, which is computable, and for many rings the map is close to an isomorphism. Since the reformulation of Nikolaus and Scholze (2018) these methods have computed K-groups that were out of reach and led to the prismatic cohomology of Bhatt, Morrow and Scholze.

**Milestone.** The Dundas-Goodwillie-McCarthy theorem: for a nilpotent extension of rings, the relative K-theory equals the relative topological cyclic homology.

## Start here

The books that most chapters of this volume cite.

- [The Local Structure of Algebraic K-Theory](https://doi.org/10.1007/978-1-4471-4393-2) - Bjørn Ian Dundas, Thomas G. Goodwillie and others, 2012, book, Springer London. A book on the cyclotomic trace, with the proof that relative K-theory and relative topological cyclic homology agree for nilpotent extensions.

## Chapters in the plan

1 K-theory of stable infinity-categories; 2 Hochschild and cyclic homology; 3 Topological Hochschild homology; 4 The circle action; 5 Cyclotomic spectra in the sense of Nikolaus and Scholze; 6 Topological cyclic homology and the cyclotomic trace; 7 The Dundas-Goodwillie-McCarthy theorem; 8 The K-theory of truncated polynomial rings and of local fields; 9 Rigidity for henselian pairs; 10 Localizing invariants and excision; 11 Syntomic cohomology and its link to prismatic cohomology; 12 Open problems: K-theory of $\mathbb{Z}/p^n$ and of $\mathbb{Z}$.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [The Local Structure of Algebraic K-Theory](https://doi.org/10.1007/978-1-4471-4393-2) - Bjørn Ian Dundas, Thomas G. Goodwillie and others, 2012, book, Springer London. A book on the cyclotomic trace, with the proof that relative K-theory and relative topological cyclic homology agree for nilpotent extensions.
- [On topological cyclic homology](https://doi.org/10.4310/ACTA.2018.v221.n2.a1) - Thomas Nikolaus and Peter Scholze, 2018, article (free), Acta Mathematica. Defines topological cyclic homology with the Tate construction and no genuine equivariant homotopy theory, the form in which the volume uses it.
- [Topological Hochschild homology and integral p-adic Hodge theory](https://doi.org/10.1007/s10240-019-00106-9) - Bhargav Bhatt, Matthew Morrow and others, 2019, article (free), Publications mathématiques de l'IHÉS. Uses topological Hochschild homology to define and study integral p-adic cohomology theories, an application of trace methods to arithmetic geometry.
- [K-theory and topological cyclic homology of henselian pairs](https://doi.org/10.1090/jams/961) - Dustin Clausen, Akhil Mathew and others, 2021, article (free), Journal of the American Mathematical Society. Proves that the fibre of the cyclotomic trace is rigid for henselian pairs, which gives many new computations of algebraic K-theory.

## Sources in the plan

Dundas, Goodwillie and McCarthy, The Local Structure of Algebraic K-Theory (2013); Loday, Cyclic Homology (1998); Nikolaus and Scholze, On topological cyclic homology (2018).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Matthew Morrow** - Volumes: [A33](../volumes/A33-trace-methods.md). Cited works: 2.
- [Peter Scholze](https://people.mpim-bonn.mpg.de/scholze/) - Born 1987, Arithmetic geometry. Defined perfectoid fields and spaces and their tilts, and set the challenge of the liquid tensor experiment in Lean. Volumes: [A10](../volumes/A10-homological-algebra.md), [A21](../volumes/A21-representations-of-p-adic-groups.md), [A33](../volumes/A33-trace-methods.md), [G13](../volumes/G13-schemes.md), [G14](../volumes/G14-cohomology-of-schemes.md), [T5](../volumes/T5-local-fields.md), [T8](../volumes/T8-diophantine-approximation.md), [T14](../volumes/T14-p-adic-hodge-theory.md) and 2 more. Cited works: 13.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [K-theory and topological cyclic homology of henselian pairs](https://doi.org/10.1090/jams/961) - Dustin Clausen, Akhil Mathew and others, 2021, article (free), Journal of the American Mathematical Society. Proves that the fibre of the cyclotomic trace is rigid for henselian pairs, which gives many new computations of algebraic K-theory.

### Recent research in the plan

The reformulation of topological cyclic homology by Nikolaus and Scholze (2018); integral p-adic Hodge theory through topological Hochschild homology (Bhatt, Morrow and Scholze, 2019); the rigidity theorem for henselian pairs (Clausen, Mathew and Morrow, 2021); excision and pullback squares for localizing invariants (Land and Tamme, 2019); Weibel's conjecture (Kerz, Strunk and Tamme, 2018); the computation of the K-theory of $\mathbb{Z}/p^n$ by Antieau, Krause and Nikolaus; the counterexamples to the telescope conjecture from algebraic K-theory (Burklund, Hahn, Levy and Schlank, 2023).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support. Spectra and topological Hochschild homology are not in Mathlib; the main theorems are stated with a written reason.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
