# G11 Characteristic Classes

This page in Vietnamese: [Tiếng Việt](../vi/volumes/G11-characteristic-classes.md).

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G11

Graduate. Status: being written. Size: 400 pages. 2 of 11 chapters written.

## Read it

- [Read online](https://math3.tamnd.com/read/g11/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/G11-characteristic-classes.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/G11-characteristic-classes.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/G11-characteristic-classes-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/G11-characteristic-classes-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [G8 Riemannian Geometry](../volumes/G8-riemannian-geometry.md), [G9 Differential Topology](../volumes/G9-differential-topology.md).

Read next: [N28 Index Theory](../volumes/N28-index-theory.md), [G15 Complex Geometry](../volumes/G15-complex-geometry.md), [G21 Gauge Theory](../volumes/G21-gauge-theory.md), [G28 Surgery Theory](../volumes/G28-surgery-theory.md), [G34 Homotopy Groups of Spheres](../volumes/G34-homotopy-groups-of-spheres.md), [C16 Quantum Field Theory](../volumes/C16-quantum-field-theory.md), [X10 Chromatic Homotopy Theory](../volumes/X10-chromatic-homotopy-theory.md).

## Why read it

Can you comb the hair on a sphere, or embed the real projective plane in R^3? Characteristic classes answer such questions: they are cohomology classes that measure how a vector bundle twists. This volume builds them in topology and in differential geometry, and you will use them to prove the signature theorem.

**Milestone.** The Hirzebruch signature theorem: the signature of a closed oriented 4k-manifold is its L-genus, a polynomial in its Pontryagin classes.

## Start here

The books that most chapters of this volume cite.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- **Characteristic Classes** - John W. Milnor and James D. Stasheff, 1974, book, Princeton University Press. Lectures of 1957 by Milnor, written up with Stasheff. The first sections define vector bundles with the tangent, normal and canonical line bundles as examples, and build induced bundles, Whitney sums and tensor products, before the Stiefel-Whitney, Chern and Pontrjagin classes.
- [K-Theory](https://doi.org/10.1201/9780429493546) - Michael F. Atiyah, 2018, book, CRC Press. Atiyah's 1967 lectures, with notes by D. W. Anderson, on vector bundles, the K-theory functor and operations in K-theory, in the CRC Press reissue.

## Chapters

### 1. Vector bundles and classifying spaces

[Read the chapter online](https://math3.tamnd.com/read/g11/classifying-spaces/).

Key ideas: Schubert symbol, classifying map of a bundle, universal vector bundle, classifying space.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- [Construction of Universal Bundles, I](https://doi.org/10.2307/1969609) - John Milnor, 1956, article, Annals of Mathematics. The first part of a paper on universal bundles. Hatcher cites the two parts together for a fibre bundle G -> EG -> BG with EG contractible, for each topological group G.
- [Construction of Universal Bundles, II](https://doi.org/10.2307/1970012) - John Milnor, 1956, article, Annals of Mathematics. The second part of a paper on universal bundles. Hatcher cites the two parts together for a fibre bundle G -> EG -> BG with EG contractible, for each topological group G.
- [Vector Bundles and K-Theory](https://pi.math.cornell.edu/~hatcher/VBKT/VB.pdf) - Allen Hatcher, 2017, lecture notes (free). Version 2.2, November 2017. The appendix on paracompactness proves in Proposition 1.20 that each CW complex is paracompact; there a paracompact space is Hausdorff by definition.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).

### 2. Stiefel-Whitney classes

[Read the chapter online](https://math3.tamnd.com/read/g11/stiefel-whitney/).

Key ideas: Leray-Hirsch theorem, characteristic class, Stiefel-Whitney class, splitting principle, Stiefel-Whitney number.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- **Characteristic Classes** - John W. Milnor and James D. Stasheff, 1974, book, Princeton University Press. Lectures of 1957 by Milnor, written up with Stasheff. The first sections define vector bundles with the tangent, normal and canonical line bundles as examples, and build induced bundles, Whitney sums and tensor products, before the Stiefel-Whitney, Chern and Pontrjagin classes.
- [Quelques propriétés globales des variétés différentiables](https://doi.org/10.1007/BF02566923) - René Thom, 1954, article (free), Commentarii Mathematici Helvetici. Introduces maps in general position to a submanifold, the spaces now named after Thom, and the cobordism groups of manifolds.
- [Spin structures on manifolds](https://doi.org/10.5169/seals-38784) - John Milnor, 1963, article (free), L'Enseignement Mathématique. Page 199 says that an SO(n)-bundle can be given a spin structure exactly if its class w_2 is zero.
- [Richtungsfelder und Fernparallelismus in n-dimensionalen Mannigfaltigkeiten](https://doi.org/10.1007/BF01199559) - Eduard Stiefel, 1935, article, Commentarii Mathematici Helvetici. In German. Studies systems of m direction fields on a closed manifold by homology classes that measure the obstruction, and shows that a closed orientable manifold of dimension 3 is parallelizable.
- [Erzeugende der Thomschen Algebra N](https://doi.org/10.1007/BF01473868) - Albrecht Dold, 1956, article, Mathematische Zeitschrift. Gives closed manifolds whose classes generate the ring of cobordism without orientation, also in the odd dimensions of the list of Thom.
- [On the non-existence of elements of Hopf invariant one](https://doi.org/10.2307/1970147) - John Frank Adams, 1960, article, Annals of Mathematics. Proves with secondary operations in cohomology that a map S^(2n-1) -> S^n of Hopf invariant one exists only for n = 2, 4 and 8. So R^n carries the product of a division algebra and S^(n-1) is parallelizable only for n = 1, 2, 4 and 8.
- [Vector Bundles and K-Theory](https://pi.math.cornell.edu/~hatcher/VBKT/VB.pdf) - Allen Hatcher, 2017, lecture notes (free). Version 2.2, November 2017. The appendix on paracompactness proves in Proposition 1.20 that each CW complex is paracompact; there a paracompact space is Hausdorff by definition.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [K-Theory](https://doi.org/10.1201/9780429493546) - Michael F. Atiyah, 2018, book, CRC Press. Atiyah's 1967 lectures, with notes by D. W. Anderson, on vector bundles, the K-theory functor and operations in K-theory, in the CRC Press reissue.
- [Reflection positivity and invertible topological phases](https://arxiv.org/abs/1604.06527) - Daniel S. Freed and Michael J. Hopkins, 2021, article (free), Geometry & Topology. [doi](https://doi.org/10.2140/gt.2021.25.1165). Gives a formula for the group of symmetry protected topological phases in terms of Thom's bordism spectra, by reflection positivity and stable homotopy theory, with computations for fermionic systems.
- [Intersection forms of spin 4-manifolds and the Pin(2)-equivariant Mahowald invariant](https://arxiv.org/abs/1812.04052) - Michael J. Hopkins, Jianfeng Lin and others, 2022, article (free), Communications of the American Mathematical Society. [doi](https://doi.org/10.1090/cams/4). Proves a 10/8+4 theorem for the intersection forms of closed spin 4-manifolds by Pin(2)-equivariant Mahowald invariants, cell diagrams and the Atiyah-Hirzebruch spectral sequence.

## Courses

- [18.906 Algebraic Topology II](https://ocw.mit.edu/courses/18-906-algebraic-topology-ii-spring-2020/) - MIT OpenCourseWare, Haynes Miller, Spring 2020, notes, problems (free). The second term of graduate algebraic topology, with lecture notes and problem sets on homotopy theory, obstruction theory, classifying spaces, spectral sequences, characteristic classes and Steenrod operations.
- [M392C Bordism: Old and New](https://people.math.harvard.edu/~dafr/M392C-2012/index.html) - University of Texas at Austin, Dan Freed, notes, problems (free). Notes of 24 lectures and four homework sets, from the Pontrjagin-Thom theorem and characteristic classes to bordism categories, invertible field theories and the cobordism hypothesis.

## People

The people whose works this volume cites most, and the people chosen for it.

- [John Milnor](https://www.math.stonybrook.edu/~jack/) - Born 1931, Differential topology. Milnor found exotic 7-spheres, counted homotopy spheres with Kervaire, and wrote Morse Theory, Topology from the Differentiable Viewpoint, the h-cobordism lectures and Characteristic Classes with Stasheff, texts that the reader meets in G4, G8 and G9. Volumes: [F14](../volumes/F14-monoidal-categories.md), [A10](../volumes/A10-homological-algebra.md), [A13](../volumes/A13-algebraic-k-theory.md), [N10](../volumes/N10-dynamical-systems.md), [G3](../volumes/G3-curves-and-surfaces.md), [G4](../volumes/G4-manifolds.md), [G5](../volumes/G5-algebraic-topology.md), [G8](../volumes/G8-riemannian-geometry.md) and 4 more. Cited works: 24.
- **Allen Hatcher** - Volumes: [F11](../volumes/F11-homotopy-type-theory.md), [G4](../volumes/G4-manifolds.md), [G5](../volumes/G5-algebraic-topology.md), [G6](../volumes/G6-riemann-surfaces.md), [G9](../volumes/G9-differential-topology.md), [G10](../volumes/G10-homotopy-theory.md), [G11](../volumes/G11-characteristic-classes.md), [G27](../volumes/G27-dimension-and-continua.md) and 1 more. Cited works: 3.
- **Michael J. Hopkins** - Volumes: [G9](../volumes/G9-differential-topology.md), [G11](../volumes/G11-characteristic-classes.md), [G35](../volumes/G35-equivariant-homotopy-theory.md), [X7](../volumes/X7-topological-field-theory.md). Cited works: 4.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).
- [Intersection forms of spin 4-manifolds and the Pin(2)-equivariant Mahowald invariant](https://arxiv.org/abs/1812.04052) - Michael J. Hopkins, Jianfeng Lin and others, 2022, article (free), Communications of the American Mathematical Society. [doi](https://doi.org/10.1090/cams/4). Proves a 10/8+4 theorem for the intersection forms of closed spin 4-manifolds by Pin(2)-equivariant Mahowald invariants, cell diagrams and the Atiyah-Hirzebruch spectral sequence.
- [Reflection positivity and invertible topological phases](https://arxiv.org/abs/1604.06527) - Daniel S. Freed and Michael J. Hopkins, 2021, article (free), Geometry & Topology. [doi](https://doi.org/10.2140/gt.2021.25.1165). Gives a formula for the group of symmetry protected topological phases in terms of Thom's bordism spectra, by reflection positivity and stable homotopy theory, with computations for fermionic systems.

## Recent research in the plan

An improvement of Furuta's 10/8 inequality for spin 4-manifolds, by equivariant stable homotopy theory (Hopkins, Lin, Shi and Xu). The classification of invertible topological phases of matter by bordism groups (Freed and Hopkins, 2021). Fibre bundles and vector bundles are in Mathlib; characteristic classes are not yet.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Topology/FiberBundle`, `Mathlib/Topology/VectorBundle`, `Mathlib/Geometry/Manifold/VectorBundle`. Little support beyond the bundles themselves.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
