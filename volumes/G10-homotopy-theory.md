# G10 Homotopy Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/G10-homotopy-theory.md).

[Awesome Math 3.0](../README.md) / [Geometry and topology](../shelves/G-geometry-and-topology.md) / G10

Graduate. Status: being written. Size: 450 pages. 1 of 11 chapters written.

## Read it

- [Read online](https://math3.tamnd.com/read/g10/) - The handbook volume on the website, chapter by chapter.

## Before and after

Read first: [G5 Algebraic Topology](../volumes/G5-algebraic-topology.md), [A10 Homological Algebra](../volumes/A10-homological-algebra.md).

Read next: [F23 Univalent Foundations](../volumes/F23-univalent-foundations.md), [A13 Algebraic K-Theory](../volumes/A13-algebraic-k-theory.md), [G28 Surgery Theory](../volumes/G28-surgery-theory.md), [G34 Homotopy Groups of Spheres](../volumes/G34-homotopy-groups-of-spheres.md), [X1 Higher Categories](../volumes/X1-higher-categories.md).

## Why read it

The homotopy groups of spheres are easy to define and hard to compute. This volume gives you the machines that compute them: fibrations, spectral sequences, cohomology operations and spectra. You will compute the first stems yourself.

**Milestone.** Serre's theorem: the homotopy groups of spheres are finite, except π_n(S^n) and π_{4k-1}(S^{2k}), which are a finite group plus one copy of Z.

## Start here

The books that most chapters of this volume cite.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- [A Concise Course in Algebraic Topology](https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf) - J. Peter May, 1999, book (free), University of Chicago Press. A first-year graduate course from the fundamental group through cofibrations, fibrations, higher homotopy groups, the Hurewicz theorem, K(π, n) spaces, characteristic classes, K-theory and cobordism.
- [More Concise Algebraic Topology: Localization, Completion, and Model Categories](https://doi.org/10.7208/chicago/9780226511795.001.0001) - J. P. May and K. Ponto, 2012, book, University of Chicago Press. The Library of Congress record gives 2012 and Crossref gives 2011 for the print edition. Part 4 introduces model categories, and Chapter 17 builds the model structures on spaces and, in Section 17.5, on simplicial sets.
- **Cohomology Operations and Applications in Homotopy Theory** - Robert E. Mosher and Martin C. Tangora, 1968, book, Harper & Row. A graduate text on cohomology operations, the Steenrod squares and the Steenrod algebra, and their use in homotopy theory; the ISBN is the 2008 Dover reprint.

## Chapters

### 1. Higher homotopy groups

[Read the chapter online](https://math3.tamnd.com/read/g10/higher-homotopy-groups/).

Key ideas: homotopy group, relative homotopy group, n-connected space, abelian space, loop space, reduced suspension, smash product, H-space and 2 more.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, book (free), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- [Über die Abbildungen der dreidimensionalen Sphäre auf die Kugelfläche](https://doi.org/10.1007/BF01457962) - Heinz Hopf, 1931, article, Mathematische Annalen. Defines the map of S^3 onto S^2 whose fibres are circles, any two of them linked once, and proves with a linking invariant that it is not homotopic to a constant map.
- **Beiträge zur Topologie der Deformationen. I. Höherdimensionale Homotopiegruppen** - Witold Hurewicz, 1935, article, Proceedings of the Koninklijke Akademie van Wetenschappen te Amsterdam. In German. Defines the homotopy groups of all dimensions and proves that they are abelian above dimension 1. The first of four notes on the topology of deformations; the later notes introduce homotopy type.
- [On the non-existence of elements of Hopf invariant one](https://doi.org/10.2307/1970147) - John Frank Adams, 1960, article, Annals of Mathematics. Proves with secondary operations in cohomology that a map S^(2n-1) -> S^n of Hopf invariant one exists only for n = 2, 4 and 8. So R^n carries the product of a division algebra and S^(n-1) is parallelizable only for n = 1, 2, 4 and 8.
- [Group-like structures in general categories I. Multiplications and comultiplications](https://doi.org/10.1007/BF01451367) - B. Eckmann and P. J. Hilton, 1962, article, Mathematische Annalen. Studies objects of a category with a multiplication or a comultiplication. The argument that two compatible products with units on one set are equal and commutative has its name from the authors.
- [Heinz Hopf](https://mathshistory.st-andrews.ac.uk/Biographies/Hopf/) - John J. O'Connor and Edmund F. Robertson, 2000, web page (free). A life of Heinz Hopf (1894 to 1971), born in Gräbschen and died in Zollikon. It says that he defined what is now known as the Hopf invariant in 1931, and that his work of 1939 on the homology of Lie groups led to Hopf algebras.
- [Witold Hurewicz](https://mathshistory.st-andrews.ac.uk/Biographies/Hurewicz/) - John J. O'Connor and Edmund F. Robertson, 2014, web page (free). A life of Witold Hurewicz (1904 to 1956), born in Łódź and died in Mérida, Mexico. It says that he is best remembered for his discovery of the higher homotopy groups in 1935 and 1936.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [A Concise Course in Algebraic Topology](https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf) - J. Peter May, 1999, book (free), University of Chicago Press. A first-year graduate course from the fundamental group through cofibrations, fibrations, higher homotopy groups, the Hurewicz theorem, K(π, n) spaces, characteristic classes, K-theory and cobordism.
- **Cohomology Operations and Applications in Homotopy Theory** - Robert E. Mosher and Martin C. Tangora, 1968, book, Harper & Row. A graduate text on cohomology operations, the Steenrod squares and the Steenrod algebra, and their use in homotopy theory; the ISBN is the 2008 Dover reprint.
- [More Concise Algebraic Topology: Localization, Completion, and Model Categories](https://doi.org/10.7208/chicago/9780226511795.001.0001) - J. P. May and K. Ponto, 2012, book, University of Chicago Press. The Library of Congress record gives 2012 and Crossref gives 2011 for the print edition. Part 4 introduces model categories, and Chapter 17 builds the model structures on spaces and, in Section 17.5, on simplicial sets.

## Courses

- [18.906 Algebraic Topology II](https://ocw.mit.edu/courses/18-906-algebraic-topology-ii-spring-2020/) - MIT OpenCourseWare, Haynes Miller, Spring 2020, notes, problems (free). The second term of graduate algebraic topology, with lecture notes and problem sets on homotopy theory, obstruction theory, classifying spaces, spectral sequences, characteristic classes and Steenrod operations.
- [18.917 Topics in Algebraic Topology: The Sullivan Conjecture](https://ocw.mit.edu/courses/18-917-topics-in-algebraic-topology-the-sullivan-conjecture-fall-2007/) - MIT OpenCourseWare, Jacob Lurie, Fall 2007, notes (free). Lecture notes on the tools of homotopy theory that enter the proof of the Sullivan conjecture.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).

## Recent research in the plan

The stable stems through dimension 90 at the prime 2, computed with the Adams spectral sequence, computer calculation and C-motivic homotopy theory (Isaksen, Wang and Xu, 2023); G34 treats them. Spectra recast as a stable ∞-category in Lurie's Higher Algebra, with its home on shelf X (X1). Simplicial sets, Kan complexes, model categories and quasi-categories in Mathlib.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Topology/Homotopy/HomotopyGroup.lean`, `Mathlib/AlgebraicTopology/SimplicialSet` (`KanComplex.lean`), `Mathlib/AlgebraicTopology/ModelCategory`, `Mathlib/AlgebraicTopology/Quasicategory`, `Mathlib/Algebra/Homology/SpectralSequence`. There is no Serre spectral sequence and no Steenrod algebra.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
