# D6 Algebraic Combinatorics

This page in Vietnamese: [Tiếng Việt](../vi/volumes/D6-algebraic-combinatorics.md).

[Awesome Math 3.0](../README.md) / [Discrete mathematics](../shelves/D-discrete-mathematics.md) / D6

Graduate. Status: being written. Size: 400 pages. 4 of 12 chapters written.

## Read it

- [Read online](https://math3.tamnd.com/read/d6/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/D6-algebraic-combinatorics.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/D6-algebraic-combinatorics.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/D6-algebraic-combinatorics-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/D6-algebraic-combinatorics-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [D2 Combinatorics](../volumes/D2-combinatorics.md), [A8 Representations of Finite Groups](../volumes/A8-representations-of-finite-groups.md).

## Why read it

Young tableaux, symmetric functions and the representations of the symmetric and general linear groups are one subject seen from three sides. This volume teaches the combinatorial side well enough that you can compute characters, tensor products and induced representations by moving boxes in tableaux.

**Milestone.** The Littlewood-Richardson rule, proved by jeu de taquin: the coefficient of s_nu in s_lambda s_mu counts Littlewood-Richardson tableaux, and it is the multiplicity in tensor products of representations of GL_n and in induced representations of symmetric groups.

## Start here

The books that most chapters of this volume cite.

- [Enumerative Combinatorics, Volume 2](https://doi.org/10.1017/CBO9780511609589) - Richard P. Stanley, 1999, book, Cambridge University Press. With an appendix by Sergey Fomin. Chapter 7 treats symmetric functions, semistandard tableaux, the Jacobi-Trudi identity by paths that do not meet, and plane partitions with MacMahon's formula.
- [Symmetric Functions and Hall Polynomials](https://doi.org/10.1093/oso/9780198534891.001.0001) - I. G. Macdonald, 1995, book, Oxford University Press. Chapter I is a systematic account of the ring of symmetric functions. Chapter II treats Hall polynomials, and Chapter III the Hall-Littlewood symmetric functions.
- [The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions](https://doi.org/10.1007/978-1-4757-6804-6) - Bruce E. Sagan, 2001, book, Springer. Builds the Specht modules of the symmetric group from tableaux and polytabloids, proves the branching rule and the hook length formula, and treats the Robinson-Schensted-Knuth correspondence and symmetric functions with the Frobenius characteristic map.

## Chapters

### 1. Partitions, tableaux and the hook length formula

[Read the chapter online](https://math3.tamnd.com/read/d6/partitions-tableaux/).

Key ideas: Young's lattice, skew diagram, horizontal strip, vertical strip, skew tableau, Bender-Knuth involution, reverse plane partition, Hillman-Grassl correspondence and 1 more.

- [Enumerative Combinatorics, Volume 2](https://doi.org/10.1017/CBO9780511609589) - Richard P. Stanley, 1999, book, Cambridge University Press. With an appendix by Sergey Fomin. Chapter 7 treats symmetric functions, semistandard tableaux, the Jacobi-Trudi identity by paths that do not meet, and plane partitions with MacMahon's formula.
- [The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions](https://doi.org/10.1007/978-1-4757-6804-6) - Bruce E. Sagan, 2001, book, Springer. Builds the Specht modules of the symmetric group from tableaux and polytabloids, proves the branching rule and the hook length formula, and treats the Robinson-Schensted-Knuth correspondence and symmetric functions with the Frobenius characteristic map.
- [Enumeration of plane partitions](https://doi.org/10.1016/0097-3165(72)90007-6) - Edward A. Bender and Donald E. Knuth, 1972, article (free), Journal of Combinatorial Theory, Series A. Counts plane partitions by the number of their rows and columns and the size of their parts. The source of the involution that exchanges the numbers of entries i and i + 1 in a semistandard tableau.
- [Reverse plane partitions and tableau hook numbers](https://doi.org/10.1016/0097-3165(76)90065-0) - A. P. Hillman and R. M. Grassl, 1976, article (free), Journal of Combinatorial Theory, Series A. A bijective proof of the product formula for the generating function of the reverse plane partitions of a shape, with one factor for each hook length.
- [Differential posets](https://doi.org/10.1090/S0894-0347-1988-0941434-9) - Richard P. Stanley, 1988, article (free), Journal of the American Mathematical Society. Introduces the posets in which the operators that go up and down satisfy DU - UD = r. Young's lattice is the main example, with r = 1. The paper counts chains and walks in these posets.
- [Hook formulas for skew shapes I. q-analogues and bijections](https://doi.org/10.1016/j.jcta.2017.09.002) - Alejandro H. Morales, Igor Pak and others, 2018, article (free), Journal of Combinatorial Theory, Series A. Proves Naruse's formula for the number of standard tableaux of a skew shape in two ways, by factorial Schur functions and by the Hillman-Grassl correspondence, and gives two q-analogues.
- [On Quantitative Substitutional Analysis](https://doi.org/10.1112/plms/s1-33.1.97) - Alfred Young, 1900, article, Proceedings of the London Mathematical Society. The first paper of the series on quantitative substitutional analysis. Introduces the arrays now called Young tableaux, and builds from their rows and columns elements of the group algebra of the symmetric group.
- [The hook graphs of the symmetric group](https://doi.org/10.4153/CJM-1954-030-1) - J. S. Frame, G. de B. Robinson and others, 1954, article, Canadian Journal of Mathematics. Proves the hook length formula, which gives the number of standard Young tableaux of a shape as n! divided by the product of the hook lengths of its cells.
- [Partition bijections, a survey](https://doi.org/10.1007/s11139-006-9576-1) - Igor Pak, 2006, article, The Ramanujan Journal. Surveys the bijective proofs of partition identities, among them the maps of Glaisher, Sylvester and Franklin, the proofs of the Jacobi triple product, and the bijections for the Rogers-Ramanujan identities.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).

### 2. Symmetric polynomials and the ring of symmetric functions

[Read the chapter online](https://math3.tamnd.com/read/d6/ring-of-symmetric-functions/).

Key ideas: ring of symmetric functions, monomial symmetric function, elementary symmetric function, fundamental theorem of symmetric functions, complete homogeneous symmetric function, omega involution, power sum symmetric function, principal specialization and 2 more.

- **Invention nouvelle en l'algèbre** - Albert Girard, 1629, book, Guillaume Iansson Blaeuw. In French. A book on algebra that ends with a short treatise on the area of spherical triangles and polygons. It states that the area of a spherical triangle is to the hemisphere as the excess of its angle sum over two right angles is to four right angles. It also gives the sums of the first four powers of the roots of an equation in terms of its coefficients.
- **Arithmetica universalis; sive de compositione et resolutione arithmetica liber** - Isaac Newton, 1707, book, Typis Academicis. In Latin. Newton's lectures on algebra, published by William Whiston. States without proof the rules, now Newton's identities, that give the sums of the powers of the roots of an equation from its coefficients.
- [Symmetric Functions and Hall Polynomials](https://doi.org/10.1093/oso/9780198534891.001.0001) - I. G. Macdonald, 1995, book, Oxford University Press. Chapter I is a systematic account of the ring of symmetric functions. Chapter II treats Hall polynomials, and Chapter III the Hall-Littlewood symmetric functions.
- [Enumerative Combinatorics, Volume 2](https://doi.org/10.1017/CBO9780511609589) - Richard P. Stanley, 1999, book, Cambridge University Press. With an appendix by Sergey Fomin. Chapter 7 treats symmetric functions, semistandard tableaux, the Jacobi-Trudi identity by paths that do not meet, and plane partitions with MacMahon's formula.
- [The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions](https://doi.org/10.1007/978-1-4757-6804-6) - Bruce E. Sagan, 2001, book, Springer. Builds the Specht modules of the symmetric group from tableaux and polytabloids, proves the branching rule and the hook length formula, and treats the Robinson-Schensted-Knuth correspondence and symmetric functions with the Frobenius characteristic map.
- [De functionibus alternantibus earumque divisione per productum e differentiis elementorum conflatum](https://doi.org/10.1515/crll.1841.22.360) - Carl Gustav Jacob Jacobi, 1841, article (free), Journal für die reine und angewandte Mathematik. In Latin. Alternating functions of n variables and their division by the product of the differences of the variables.
- [Invariant theory, tensors and group characters](https://doi.org/10.1098/rsta.1944.0001) - D. E. Littlewood, 1944, article, Philosophical Transactions of the Royal Society of London. Series A, Mathematical and Physical Sciences. Uses the S-functions, now called Schur functions, to find the numbers of concomitants of ground forms.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).

### 3. The classical bases and the Hall inner product

[Read the chapter online](https://math3.tamnd.com/read/d6/hall-inner-product/).

Key ideas: contingency table, Cauchy kernel, Hall inner product, forgotten symmetric function, skewing operator.

- [Symmetric Functions and Hall Polynomials](https://doi.org/10.1093/oso/9780198534891.001.0001) - I. G. Macdonald, 1995, book, Oxford University Press. Chapter I is a systematic account of the ring of symmetric functions. Chapter II treats Hall polynomials, and Chapter III the Hall-Littlewood symmetric functions.
- [Enumerative Combinatorics, Volume 2](https://doi.org/10.1017/CBO9780511609589) - Richard P. Stanley, 1999, book, Cambridge University Press. With an appendix by Sergey Fomin. Chapter 7 treats symmetric functions, semistandard tableaux, the Jacobi-Trudi identity by paths that do not meet, and plane partitions with MacMahon's formula.
- [Symmetric functions and P-recursiveness](https://doi.org/10.1016/0097-3165(90)90060-a) - Ira M. Gessel, 1990, article (free), Journal of Combinatorial Theory, Series A. Counts regular graphs and other objects by the scalar product of symmetric functions, and reports that Redfield introduced this product in 1927 and Hall found it again in 1957.
- [The Theory of Group-Reduced Distributions](https://doi.org/10.2307/2370675) - J. Howard Redfield, 1927, article, American Journal of Mathematics. Counts the classes of distributions under a group with the cycle index, ten years before Pólya. The paper went almost unnoticed until Harary and Palmer explained its methods in 1967.

### 4. Schur functions: tableaux and alternants

[Read the chapter online](https://math3.tamnd.com/read/d6/schur-functions/).

Key ideas: Schur function, skew Schur function, alternant, bialternant formula, Cauchy determinant, Cauchy identity, dual Cauchy identity, Pieri rule and 2 more.

- **Combinatory Analysis, Volume II** - Percy A. MacMahon, 1916, book (free), Cambridge University Press. The second volume of MacMahon's treatise. It counts the plane partitions in a box and finds the product formula for their number.
- [Symmetric Functions and Hall Polynomials](https://doi.org/10.1093/oso/9780198534891.001.0001) - I. G. Macdonald, 1995, book, Oxford University Press. Chapter I is a systematic account of the ring of symmetric functions. Chapter II treats Hall polynomials, and Chapter III the Hall-Littlewood symmetric functions.
- [Young Tableaux: With Applications to Representation Theory and Geometry](https://doi.org/10.1017/CBO9780511626241) - William Fulton, 1997, book, Cambridge University Press. Part I builds the calculus of tableaux from row insertion and sliding, with the plactic monoid and the Littlewood-Richardson rule. Parts II and III apply it to representations of symmetric and general linear groups and to flag varieties.
- [Proofs and Confirmations: The Story of the Alternating-Sign Matrix Conjecture](https://doi.org/10.1017/CBO9780511613449) - David M. Bressoud, 1999, book, Cambridge University Press. The story of the alternating-sign matrix conjecture and of its proof.
- [Enumerative Combinatorics, Volume 2](https://doi.org/10.1017/CBO9780511609589) - Richard P. Stanley, 1999, book, Cambridge University Press. With an appendix by Sergey Fomin. Chapter 7 treats symmetric functions, semistandard tableaux, the Jacobi-Trudi identity by paths that do not meet, and plane partitions with MacMahon's formula.
- [De functionibus alternantibus earumque divisione per productum e differentiis elementorum conflatum](https://doi.org/10.1515/crll.1841.22.360) - Carl Gustav Jacob Jacobi, 1841, article (free), Journal für die reine und angewandte Mathematik. In Latin. Alternating functions of n variables and their division by the product of the differences of the variables.
- [Ueber den Zusammenhang zwischen einigen Formen von symmetrischen Functionen](https://doi.org/10.1515/crll.1882.93.89) - C. Kostka, 1882, article, Journal für die reine und angewandte Mathematik. In German. The title is "On the connection between some forms of symmetric functions".

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Young Tableaux: With Applications to Representation Theory and Geometry](https://doi.org/10.1017/CBO9780511626241) - William Fulton, 1996, book, Cambridge University Press. A short text on tableaux, from the Schensted and jeu de taquin operations to the Littlewood-Richardson rule, with the representations of symmetric and general linear groups and the geometry of flag varieties.
- [On vanishing of Kronecker coefficients](https://doi.org/10.1007/s00037-017-0158-y) - Christian Ikenmeyer, Ketan D. Mulmuley and others, 2017, article, Computational Complexity. Shows that deciding whether a Kronecker coefficient of the symmetric group is positive is NP-hard, and links this to geometric complexity theory.
- [A proof of the shuffle conjecture](https://doi.org/10.1090/jams/893) - Erik Carlsson and Anton Mellit, 2018, article, Journal of the American Mathematical Society. Proves the shuffle conjecture, which gives the Frobenius series of the diagonal harmonics as a sum over parking functions, with a new algebra of operators, the Dyck path algebra.
- [No occurrence obstructions in geometric complexity theory](https://doi.org/10.1090/jams/908) - Peter Bürgisser, Christian Ikenmeyer and others, 2019, article, Journal of the American Mathematical Society. Shows that occurrence obstructions cannot separate the permanent from the determinant, which closes one approach of geometric complexity theory.
- [A proof of the Stanley-Stembridge conjecture](https://arxiv.org/abs/2410.12758) - Tatsuyuki Hikita, 2024, preprint (free). Proves that the chromatic symmetric function of the incomparability graph of a unit interval order is e-positive, the conjecture of Stanley and Stembridge.

## People

The people whose works this volume cites most, and the people chosen for it.

- **Christian Ikenmeyer** - Volumes: [D6](../volumes/D6-algebraic-combinatorics.md). Cited works: 2.
- **Greta Panova** - Volumes: [D6](../volumes/D6-algebraic-combinatorics.md), [D13](../volumes/D13-posets-lattices-matroids.md). Cited works: 3.
- **Igor Pak** - Volumes: [G26](../volumes/G26-convex-geometry.md), [D2](../volumes/D2-combinatorics.md), [D6](../volumes/D6-algebraic-combinatorics.md), [D13](../volumes/D13-posets-lattices-matroids.md), [D20](../volumes/D20-linear-extensions-and-dimension.md). Cited works: 4.
- [Richard P. Stanley](https://math.mit.edu/~rstan/) - Born 1944, Enumerative and algebraic combinatorics. Wrote Enumerative Combinatorics and Catalan Numbers, the main sources of D2, and proved that the chromatic polynomial at -1 counts the acyclic orientations of a graph, a theorem of D3. Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A9](../volumes/A9-lie-algebras.md), [G26](../volumes/G26-convex-geometry.md), [D1](../volumes/D1-discrete-mathematics.md), [D2](../volumes/D2-combinatorics.md), [D3](../volumes/D3-graph-theory.md), [D6](../volumes/D6-algebraic-combinatorics.md), [D11](../volumes/D11-olympiad-combinatorics.md) and 2 more. Cited works: 11.
- [William Fulton](https://lsa.umich.edu/content/dam/math-assets/math-document/W--Fulton-memoir.pdf) - Born 1939, Algebraic geometry. Fulton wrote Algebraic Curves, a first course in algebraic geometry, and Algebraic Topology: A First Course, which the reader meets in G5, G6 and G7. Volumes: [A8](../volumes/A8-representations-of-finite-groups.md), [A9](../volumes/A9-lie-algebras.md), [N2](../volumes/N2-multivariable-calculus.md), [G5](../volumes/G5-algebraic-topology.md), [G6](../volumes/G6-riemann-surfaces.md), [G7](../volumes/G7-algebraic-varieties.md), [G14](../volumes/G14-cohomology-of-schemes.md), [G38](../volumes/G38-enumerative-geometry.md) and 1 more. Cited works: 7.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).
- [A proof of the Stanley-Stembridge conjecture](https://arxiv.org/abs/2410.12758) - Tatsuyuki Hikita, 2024, preprint (free). Proves that the chromatic symmetric function of the incomparability graph of a unit interval order is e-positive, the conjecture of Stanley and Stembridge.

## Recent research in the plan

The shuffle conjecture on diagonal harmonics was proved by Carlsson and Mellit (2018). A proof of the Stanley-Stembridge conjecture on the e-positivity of chromatic symmetric functions of unit interval graphs was posted by Hikita in 2024. Deciding the positivity of Kronecker coefficients is NP-hard (Ikenmeyer, Mulmuley and Walter, 2017), and occurrence obstructions cannot separate the permanent from the determinant in geometric complexity theory (Bürgisser, Ikenmeyer and Panova, 2019). A combinatorial rule for the Kronecker coefficients and for plethysm coefficients is still open, and the question of which such coefficients are counted by a #P function drives a line of work by Pak and coauthors.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Combinatorics/Young` (`YoungDiagram.lean`, `SemistandardTableau.lean`), `Mathlib/RingTheory/MvPolynomial/Symmetric` (including `FundamentalTheorem.lean`, `NewtonIdentities.lean`), `Mathlib/RepresentationTheory`; Schur functions and RSK have little support.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
