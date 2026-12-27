# A6 Modules

This page in Vietnamese: [Tiếng Việt](../vi/volumes/A6-modules.md).

[Awesome Math 3.0](../README.md) / [Algebra](../shelves/A-algebra.md) / A6

Undergraduate, year 3. Status: released. Size: 400 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/a6/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/A6-modules.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/A6-modules.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/A6-modules-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/A6-modules-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [A2 Advanced Linear Algebra](../volumes/A2-advanced-linear-algebra.md), [A4 Rings](../volumes/A4-rings.md).

Read next: [A7 Commutative Algebra](../volumes/A7-commutative-algebra.md), [A8 Representations of Finite Groups](../volumes/A8-representations-of-finite-groups.md), [A9 Lie Algebras](../volumes/A9-lie-algebras.md), [A10 Homological Algebra](../volumes/A10-homological-algebra.md), [A18 Noncommutative Rings](../volumes/A18-noncommutative-rings.md).

## Why read it

A module is a vector space over a ring. This volume gives you the constructions that all of later algebra uses: tensor products, Hom, exact sequences, projective and flat modules. It ends with the classification of semisimple rings, which is the algebra behind the representations of finite groups.

**Milestone.** The Artin-Wedderburn theorem: a semisimple ring is a finite product of matrix rings over division rings.

## Start here

The books that most chapters of this volume cite.

- [Lectures on Modules and Rings](https://doi.org/10.1007/978-1-4612-0525-8) - T. Y. Lam, 1999, book, Springer. A graduate text with many examples and exercises. It covers free, projective, injective and flat modules, rings of quotients, and Morita theory.
- [Rings and Categories of Modules](https://doi.org/10.1007/978-1-4612-4418-9) - Frank W. Anderson and Kent R. Fuller, 1992, book, Springer. A graduate text on modules over rings that are not commutative. It covers semisimple and Artinian rings, injective and projective modules, and Morita equivalence, in the language of categories.
- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- [A First Course in Noncommutative Rings](https://doi.org/10.1007/978-1-4419-8616-0) - T. Y. Lam, 2001, book, Springer. A graduate text on rings that are not commutative. It covers the Jacobson radical, semisimple and Artinian rings, representations of groups, local and semilocal rings, and the Krull-Schmidt theorem.
- [Algebra](https://doi.org/10.1007/978-1-4613-0041-0) - Serge Lang, 2002, book, Springer. Revised third edition. Chapter XIV treats one endomorphism through modules over a polynomial ring, with the Cayley-Hamilton theorem over a commutative ring. Chapter XVI treats the tensor product of modules by its universal property, with extension of the base ring.

## Chapters

### 1. Modules over a ring

[Read the chapter online](https://math3.tamnd.com/read/a6/modules-over-rings/).

Key ideas: left module, right module, opposite ring, bimodule, group algebra, Weyl algebra, endomorphism ring, quiver and 3 more.

- [Rings and Categories of Modules](https://doi.org/10.1007/978-1-4612-4418-9) - Frank W. Anderson and Kent R. Fuller, 1992, book, Springer. A graduate text on modules over rings that are not commutative. It covers semisimple and Artinian rings, injective and projective modules, and Morita equivalence, in the language of categories.
- [Lectures on Modules and Rings](https://doi.org/10.1007/978-1-4612-0525-8) - T. Y. Lam, 1999, book, Springer. A graduate text with many examples and exercises. It covers free, projective, injective and flat modules, rings of quotients, and Morita theory.
- [On quaternions; or on a new system of imaginaries in algebra](https://doi.org/10.1080/14786444408644923) - William Rowan Hamilton, 1844, article, The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science. The first part of the series of papers in which Hamilton published the quaternions, with the rules for the products of the units i, j and k.
- [Hyperkomplexe Größen und Darstellungstheorie](https://doi.org/10.1007/BF01187794) - Emmy Noether, 1929, article, Mathematische Zeitschrift. Treats a representation of an algebra as a module over it, so that the theory of representations becomes the theory of modules over rings that need not be commutative.
- [Unzerlegbare Darstellungen I](https://doi.org/10.1007/BF01298413) - Peter Gabriel, 1972, article, Manuscripta Mathematica. Introduces representations of quivers and proves that a connected quiver has finitely many indecomposable representations exactly when its graph is a Dynkin diagram of type A, D or E.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 2. Exact sequences and the snake lemma

[Read the chapter online](https://math3.tamnd.com/read/a6/exact-sequences/).

Key ideas: five lemma, snake lemma, connecting homomorphism, extension of modules, index of a map, chain complex, homology of a complex.

- [Homological Algebra](https://doi.org/10.1515/9781400883844) - Henri Cartan and Samuel Eilenberg, 1956, book, Princeton University Press. The book that founded homological algebra as a subject. It defines derived functors of modules over any ring and proves the long exact sequences.
- [Homology](https://doi.org/10.1007/978-3-642-62029-4) - Saunders Mac Lane, 1963, book, Springer. A classic text on homological algebra over rings. It treats exact sequences, diagram lemmas, extensions of modules and the groups Ext and Tor.
- [Erweiterung von Gruppen und ihren Isomorphismen](https://doi.org/10.1007/BF01170643) - Reinhold Baer, 1934, article, Mathematische Zeitschrift. Studies the extensions of one abelian group by another, defines their equivalence and the sum of two extensions, now called the Baer sum.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 3. Free and projective modules

[Read the chapter online](https://math3.tamnd.com/read/a6/projective-modules/).

Key ideas: projective module, stably free module, projective resolution, Koszul complex.

- [Homological Algebra](https://doi.org/10.1515/9781400883844) - Henri Cartan and Samuel Eilenberg, 1956, book, Princeton University Press. The book that founded homological algebra as a subject. It defines derived functors of modules over any ring and proves the long exact sequences.
- [Rings and Categories of Modules](https://doi.org/10.1007/978-1-4612-4418-9) - Frank W. Anderson and Kent R. Fuller, 1992, book, Springer. A graduate text on modules over rings that are not commutative. It covers semisimple and Artinian rings, injective and projective modules, and Morita equivalence, in the language of categories.
- [Lectures on Modules and Rings](https://doi.org/10.1007/978-1-4612-0525-8) - T. Y. Lam, 1999, book, Springer. A graduate text with many examples and exercises. It covers free, projective, injective and flat modules, rings of quotients, and Morita theory.
- [Ueber die Theorie der algebraischen Formen](https://doi.org/10.1007/BF01208503) - David Hilbert, 1890, article, Mathematische Annalen. In German. Proves that every ideal of a polynomial ring in finitely many variables over a field or over the integers has a finite basis, and uses this to show that the invariants of a system of forms are generated by finitely many of them.
- [Rechteckige Systeme und Moduln in algebraischen Zahlkörpern. I](https://doi.org/10.1007/BF01456849) - Ernst Steinitz, 1911, article, Mathematische Annalen. In German. Studies finitely generated modules over the ring of integers of a number field, and shows that such a module without torsion is a direct sum of ideals, determined by its rank and the class of one ideal.
- [Faisceaux algébriques cohérents](https://doi.org/10.2307/1969915) - Jean-Pierre Serre, 1955, article, Annals of Mathematics. In French. Founds the theory of coherent sheaves on algebraic varieties, and asks whether every finitely generated projective module over a polynomial ring over a field is free.
- [Projective modules](https://doi.org/10.2307/1970252) - Irving Kaplansky, 1958, article, Annals of Mathematics. Proves that every projective module is a direct sum of countably generated ones, and that every projective module over a local ring is free, also when it is not finitely generated.
- [Projective modules over polynomial rings](https://doi.org/10.1007/BF01390008) - Daniel Quillen, 1976, article, Inventiones Mathematicae. Proves that every finitely generated projective module over a polynomial ring over a field, or over a principal ideal domain, is free, by a patching argument from the local case.
- **Projective modules over polynomial rings are free** - Andrei A. Suslin, 1976, article, Soviet Mathematics Doklady. Proves, at the same time as Quillen and by a different method, that every finitely generated projective module over a polynomial ring over a field is free. Translated from Doklady Akademii Nauk SSSR 229 (1976).
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 4. The structure theorem at work

[Read the chapter online](https://math3.tamnd.com/read/a6/pid-modules-at-work/).

Key ideas: Hermite normal form, critical group, chip firing.

- [Algebraic Graph Theory](https://doi.org/10.1007/978-1-4613-0163-9) - Chris Godsil and Gordon Royle, 2001, book, Springer. A book on graphs through their matrices and groups. Chapters 8, 9 and 13 cover the eigenvalues of graphs, interlacing and the Laplacian, Chapter 10 strongly regular graphs.
- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- [On systems of linear indeterminate equations and congruences](https://doi.org/10.1098/rstl.1861.0016) - Henry John Stephen Smith, 1861, article (free), Philosophical Transactions of the Royal Society of London. The diagonal form of a matrix of integers under unimodular operations, with the gcds of the minors as its invariants.
- [Elementary divisors and modules](https://doi.org/10.1090/S0002-9947-1949-0031470-3) - Irving Kaplansky, 1949, article (free), Transactions of the American Mathematical Society. Defines the elementary divisor rings, the commutative rings over which every matrix is equivalent to a diagonal matrix whose entries divide one another in turn, and studies the modules over them.
- [Sur l'introduction des variables continues dans la théorie des nombres](https://doi.org/10.1515/crll.1851.41.191) - Charles Hermite, 1851, article, Journal für die reine und angewandte Mathematik. In French. Brings a matrix of integers to a triangular form by unimodular operations on its rows, the form now called the Hermite normal form, as a step in the reduction of quadratic forms.
- [Theorie der linearen Formen mit ganzen Coefficienten](https://doi.org/10.1515/crll.1879.86.146) - Ferdinand Georg Frobenius, 1879, article, Journal für die reine und angewandte Mathematik. In German. Reduces a matrix of integers or of polynomials to a diagonal form by elementary operations, and shows that two matrices are similar exactly when their characteristic matrices have the same invariant factors.
- [Rechteckige Systeme und Moduln in algebraischen Zahlkörpern. I](https://doi.org/10.1007/BF01456849) - Ernst Steinitz, 1911, article, Mathematische Annalen. In German. Studies finitely generated modules over the ring of integers of a number field, and shows that such a module without torsion is a direct sum of ideals, determined by its rank and the class of one ideal.
- [Abelian groups without elements of finite order](https://doi.org/10.1215/S0012-7094-37-00308-9) - Reinhold Baer, 1937, article, Duke Mathematical Journal. Studies torsion-free abelian groups of any rank, and proves that the group of all integer sequences is not free.
- **Additive Gruppen von Folgen ganzer Zahlen** - Ernst Specker, 1950, article, Portugaliae Mathematica. In German. Proves that every countable subgroup of the group of integer sequences is free, and that every homomorphism from this group to the integers depends on finitely many terms.
- [Self-organized critical state of sandpile automaton models](https://doi.org/10.1103/PhysRevLett.64.1613) - Deepak Dhar, 1990, article, Physical Review Letters. Proves that the sandpile model is abelian, gives the burning test for recurrent configurations, and shows that their number is the determinant of the reduced Laplacian.
- [Chip-firing and the critical group of a graph](https://doi.org/10.1023/A:1018611014097) - Norman L. Biggs, 1999, article, Journal of Algebraic Combinatorics. Names the critical group of a graph, proves that the recurrent configurations of chip firing form a group isomorphic to it, and computes it for families of graphs, among them the wheels.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 5. Tensor products of modules

[Read the chapter online](https://math3.tamnd.com/read/a6/tensor-modules/).

Key ideas: balanced map, tensor product of modules, extension of scalars, algebra over a ring, tensor product of algebras.

- **Die lineale Ausdehnungslehre, ein neuer Zweig der Mathematik** - Hermann Grassmann, 1844, book (free), Otto Wigand, Leipzig. In German. The first theory of quantities of many dimensions built from sums and multiples. Lloyd C. Kannenberg translated it into English as A New Branch of Mathematics (Open Court, 1995).
- [Lectures on Modules and Rings](https://doi.org/10.1007/978-1-4612-0525-8) - T. Y. Lam, 1999, book, Springer. A graduate text with many examples and exercises. It covers free, projective, injective and flat modules, rings of quotients, and Morita theory.
- [Algebra](https://doi.org/10.1007/978-1-4613-0041-0) - Serge Lang, 2002, book, Springer. Revised third edition. Chapter XIV treats one endomorphism through modules over a polynomial ring, with the Cayley-Hamilton theorem over a commutative ring. Chapter XVI treats the tensor product of modules by its universal property, with extension of the base ring.
- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- [Tensor products of Abelian groups](https://doi.org/10.1215/S0012-7094-38-00442-9) - Hassler Whitney, 1938, article, Duke Mathematical Journal. Defines the tensor product of two abelian groups as a quotient of a free group, the construction that this chapter uses for vector spaces.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 6. Hom and the tensor-Hom adjunction

[Read the chapter online](https://math3.tamnd.com/read/a6/hom-adjunction/).

Key ideas: dual module, tensor-Hom adjunction, induced module.

- [Lectures on Modules and Rings](https://doi.org/10.1007/978-1-4612-0525-8) - T. Y. Lam, 1999, book, Springer. A graduate text with many examples and exercises. It covers free, projective, injective and flat modules, rings of quotients, and Morita theory.
- [Algebra](https://doi.org/10.1007/978-1-4613-0041-0) - Serge Lang, 2002, book, Springer. Revised third edition. Chapter XIV treats one endomorphism through modules over a polynomial ring, with the Cayley-Hamilton theorem over a commutative ring. Chapter XVI treats the tensor product of modules by its universal property, with extension of the base ring.
- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- [General theory of natural equivalences](https://doi.org/10.1090/S0002-9947-1945-0013131-6) - Samuel Eilenberg and Saunders Mac Lane, 1945, article (free), Transactions of the American Mathematical Society. The paper that defined categories, functors and natural transformations, to make precise the sense in which the map from a vector space to its double dual is natural.
- [Adjoint functors](https://doi.org/10.1090/S0002-9947-1958-0131451-0) - Daniel M. Kan, 1958, article (free), Transactions of the American Mathematical Society. The paper that introduced adjoint functors. It defines the direct and inverse limits of a functor from any small category, and describes them as adjoints of the diagonal functor.
- **Über Relationen zwischen den Charakteren einer Gruppe und denen ihrer Untergruppen** - Georg Frobenius, 1898, article, Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin. In German. Builds the character of a group induced from a character of a subgroup, and proves the reciprocity law between induction and restriction.
- **Über die mit einer Matrix vertauschbaren Matrizen** - Georg Frobenius, 1910, article, Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin. In German. Finds the dimension of the space of matrices that commute with a given matrix, from its invariant factors, and shows that it is at least the size of the matrix.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 7. Injective and flat modules, and localization

[Read the chapter online](https://math3.tamnd.com/read/a6/injective-flat/).

Key ideas: injective module, divisible module, Prüfer group, character module, flat module, localized module.

- [Homological Algebra](https://doi.org/10.1515/9781400883844) - Henri Cartan and Samuel Eilenberg, 1956, book, Princeton University Press. The book that founded homological algebra as a subject. It defines derived functors of modules over any ring and proves the long exact sequences.
- [An Introduction to the Theory of Groups](https://doi.org/10.1007/978-1-4612-4176-8) - Joseph J. Rotman, 1995, book, Springer. A text on groups for a graduate course. Chapter 1 starts from permutations and their cycles before the axioms, Chapter 2 proves the isomorphism theorems, and Chapter 3 treats symmetric groups and actions.
- [Lectures on Modules and Rings](https://doi.org/10.1007/978-1-4612-0525-8) - T. Y. Lam, 1999, book, Springer. A graduate text with many examples and exercises. It covers free, projective, injective and flat modules, rings of quotients, and Morita theory.
- [Algebra](https://doi.org/10.1007/978-1-4613-0041-0) - Serge Lang, 2002, book, Springer. Revised third edition. Chapter XIV treats one endomorphism through modules over a polynomial ring, with the Cayley-Hamilton theorem over a commutative ring. Chapter XVI treats the tensor product of modules by its universal property, with extension of the base ring.
- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- [Abelian groups that are direct summands of every containing abelian group](https://doi.org/10.1090/S0002-9904-1940-07306-9) - Reinhold Baer, 1940, article (free), Bulletin of the American Mathematical Society. Shows that an abelian group is a direct summand of every group that contains it exactly when it is divisible, and proves the criterion for injective modules that extends maps from ideals.
- [Géométrie algébrique et géométrie analytique](https://doi.org/10.5802/aif.59) - Jean-Pierre Serre, 1956, article (free), Annales de l'Institut Fourier. In French. Compares algebraic and analytic varieties over the complex numbers. It defines flat modules and uses them to compare the local rings of the two kinds.
- [A module is flat if and only if its character module is injective](https://doi.org/10.4153/CMB-1964-021-9) - Joachim Lambek, 1964, article (free), Canadian Mathematical Bulletin. Proves the test of the title with the tensor-Hom adjunction, and uses it to move results between flat and injective modules.
- [Untersuchungen über die Zerlegbarkeit der abzählbaren primären Abelschen Gruppen](https://doi.org/10.1007/BF01504333) - Heinz Prüfer, 1923, article, Mathematische Zeitschrift. In German. Studies when a countable abelian p-group is a direct sum of cyclic groups. The groups now named after Prüfer appear in this work.
- [Abelian groups without elements of finite order](https://doi.org/10.1215/S0012-7094-37-00308-9) - Reinhold Baer, 1937, article, Duke Mathematical Journal. Studies torsion-free abelian groups of any rank, and proves that the group of all integer sequences is not free.
- [Über injektive Moduln](https://doi.org/10.1007/BF01899665) - Beno Eckmann and Andreas Schopf, 1953, article, Archiv der Mathematik. In German. Shows that each module lies in a smallest injective module, now called its injective hull.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 8. Tensor, symmetric and exterior algebras

[Read the chapter online](https://math3.tamnd.com/read/a6/tensor-algebras/).

Key ideas: tensor algebra, free algebra, symmetric algebra, Fitting ideal, Clifford algebra.

- **Die lineale Ausdehnungslehre, ein neuer Zweig der Mathematik** - Hermann Grassmann, 1844, book (free), Otto Wigand, Leipzig. In German. The first theory of quantities of many dimensions built from sums and multiples. Lloyd C. Kannenberg translated it into English as A New Branch of Mathematics (Open Court, 1995).
- **Algebra I, Chapters 1-3** - Nicolas Bourbaki, 1989, book, Springer. Chapter III builds the tensor, symmetric and exterior algebras of a module over a commutative ring by universal properties, and the determinant from the exterior powers.
- [Commutative Algebra with a View Toward Algebraic Geometry](https://doi.org/10.1007/978-1-4612-5350-1) - David Eisenbud, 1995, book, Springer. Chapter 20 treats Fitting ideals, with the number of generators of a module and its annihilator.
- [Algebra](https://doi.org/10.1007/978-1-4613-0041-0) - Serge Lang, 2002, book, Springer. Revised third edition. Chapter XIV treats one endomorphism through modules over a polynomial ring, with the Cayley-Hamilton theorem over a commutative ring. Chapter XVI treats the tensor product of modules by its universal property, with extension of the base ring.
- **Abstract Algebra** - David S. Dummit and Richard M. Foote, 2004, book, Wiley. A long standard text on groups, rings, modules and fields. Chapter 2 treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups; Section 3.2 treats cosets and Lagrange's theorem; Proposition 18 of Section 9.5 proves that a finite subgroup of the multiplicative group of a field is cyclic. Chapter 10 treats modules, and Section 10.5 exact sequences and projective, injective and flat modules. Chapter 12 proves the structure theorem for finitely generated modules over a principal ideal domain, and derives the rational canonical form and the Jordan form from it.
- [Applications of Grassmann's extensive algebra](https://doi.org/10.2307/2369379) - William Kingdon Clifford, 1878, article (free), American Journal of Mathematics. Joins Grassmann's products with Hamilton's quaternions. Takes units that anticommute and square to -1, and finds the algebras that they generate.
- **Die Determinantenideale eines Moduls** - Hans Fitting, 1936, article (free), Jahresbericht der Deutschen Mathematiker-Vereinigung. In German. Defines the ideals of minors of a module given by generators and relations, and proves that they depend only on the module.
- [On quaternions; or on a new system of imaginaries in algebra](https://doi.org/10.1080/14786444408644923) - William Rowan Hamilton, 1844, article, The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science. The first part of the series of papers in which Hamilton published the quaternions, with the rules for the products of the units i, j and k.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 9. Chain conditions, length and the Krull-Schmidt theorem

[Read the chapter online](https://math3.tamnd.com/read/a6/length-krull-schmidt/).

Key ideas: Artinian module, module of finite length, length of a module, indecomposable module, local ring, Krull-Schmidt theorem.

- [A First Course in Noncommutative Rings](https://doi.org/10.1007/978-1-4419-8616-0) - T. Y. Lam, 2001, book, Springer. A graduate text on rings that are not commutative. It covers the Jacobson radical, semisimple and Artinian rings, representations of groups, local and semilocal rings, and the Krull-Schmidt theorem.
- [Über die Zerlegung der endlichen Gruppen in direkte unzerlegbare Faktoren](https://doi.org/10.1515/crll.1911.139.293) - Robert Remak, 1911, article, Journal für die reine und angewandte Mathematik. In German. Proves that the indecomposable direct factors of a finite group are unique up to isomorphism and order.
- [Idealtheorie in Ringbereichen](https://doi.org/10.1007/BF01464225) - Emmy Noether, 1921, article, Mathematische Annalen. In German. Founds the theory of ideals of commutative rings on the ascending chain condition, and uses the abstract ring as its object.
- [Über verallgemeinerte endliche Abelsche Gruppen](https://doi.org/10.1007/BF01506226) - Wolfgang Krull, 1925, article, Mathematische Zeitschrift. In German. Proves the uniqueness of the indecomposable summands for abelian groups with operators that satisfy both chain conditions, which are modules of finite length.
- [Über unendliche Gruppen mit endlicher Kette](https://doi.org/10.1007/BF01180517) - Otto Schmidt, 1928, article, Mathematische Zeitschrift. In German. Extends Remak's theorem to groups, possibly infinite, with chain conditions on their normal subgroups.
- [Die Theorie der Automorphismenringe Abelscher Gruppen und ihr Analogon bei nicht kommutativen Gruppen](https://doi.org/10.1007/BF01448909) - Hans Fitting, 1933, article, Mathematische Annalen. In German. Studies the rings of endomorphisms of groups, proves the decomposition of a module of finite length by one endomorphism, and gives a proof of the Krull-Schmidt theorem from it.
- [Corrections and supplementaries to my paper concerning Krull-Remak-Schmidt's theorem](https://doi.org/10.1017/S002776300002290X) - Gorô Azumaya, 1950, article, Nagoya Mathematical Journal. Proves the uniqueness of decompositions into summands with local endomorphism rings, for any number of summands and without chain conditions.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 10. Simple and semisimple modules

[Read the chapter online](https://math3.tamnd.com/read/a6/semisimple-modules/).

Key ideas: simple module, Schur's lemma, semisimple module, isotypic component, socle, semisimple ring.

- [Rings and Categories of Modules](https://doi.org/10.1007/978-1-4612-4418-9) - Frank W. Anderson and Kent R. Fuller, 1992, book, Springer. A graduate text on modules over rings that are not commutative. It covers semisimple and Artinian rings, injective and projective modules, and Morita equivalence, in the language of categories.
- [A First Course in Noncommutative Rings](https://doi.org/10.1007/978-1-4419-8616-0) - T. Y. Lam, 2001, book, Springer. A graduate text on rings that are not commutative. It covers the Jacobson radical, semisimple and Artinian rings, representations of groups, local and semilocal rings, and the Krull-Schmidt theorem.
- **Neue Begründung der Theorie der Gruppencharaktere** - Issai Schur, 1905, article (free), Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin. In German. Schur rebuilds the theory of the characters of a finite group from one lemma, that a matrix commuting with an irreducible representation is a scalar. He derives the orthogonality relations from it by averaging over the group.
- [Ueber den arithmetischen Charakter der Coefficienten der Substitutionen endlicher linearer Substitutionsgruppen](https://doi.org/10.1007/BF01444297) - Heinrich Maschke, 1898, article, Mathematische Annalen. In German. On the arithmetic nature of the coefficients of finite groups of linear substitutions. It proves a special case of the complete reducibility that maschke1899 proves in general.
- [Beweis des Satzes, dass diejenigen endlichen linearen Substitutionsgruppen, in welchen einige durchgehends verschwindende Coefficienten auftreten, intransitiv sind](https://doi.org/10.1007/BF01476165) - Heinrich Maschke, 1899, article, Mathematische Annalen. In German. Maschke shows that a finite group of linear substitutions with complex coefficients that leaves a subspace invariant also leaves a complement invariant, so each such representation is a sum of irreducible ones.
- [On Hypercomplex Numbers](https://doi.org/10.1112/plms/s2-6.1.77) - Joseph Henry Maclagan Wedderburn, 1908, article, Proceedings of the London Mathematical Society. Wedderburn proves that a finite-dimensional semisimple algebra over a field is a product of matrix algebras over division algebras, and that each finite-dimensional algebra is a semisimple one extended by a nilpotent ideal.
- [Hyperkomplexe Größen und Darstellungstheorie](https://doi.org/10.1007/BF01187794) - Emmy Noether, 1929, article, Mathematische Zeitschrift. Treats a representation of an algebra as a module over it, so that the theory of representations becomes the theory of modules over rings that need not be commutative.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 11. Artinian rings and the Artin-Wedderburn theorem

[Read the chapter online](https://math3.tamnd.com/read/a6/artin-wedderburn/).

Key ideas: minimal left ideal, simple ring, Artin-Wedderburn theorem, semisimple algebra.

- [Rings and Categories of Modules](https://doi.org/10.1007/978-1-4612-4418-9) - Frank W. Anderson and Kent R. Fuller, 1992, book, Springer. A graduate text on modules over rings that are not commutative. It covers semisimple and Artinian rings, injective and projective modules, and Morita equivalence, in the language of categories.
- [A First Course in Noncommutative Rings](https://doi.org/10.1007/978-1-4419-8616-0) - T. Y. Lam, 2001, book, Springer. A graduate text on rings that are not commutative. It covers the Jacobson radical, semisimple and Artinian rings, representations of groups, local and semilocal rings, and the Krull-Schmidt theorem.
- [Les groupes bilinéaires et les systèmes de nombres complexes](https://doi.org/10.5802/afst.143) - Élie Cartan, 1898, article (free), Annales de la Faculté des sciences de Toulouse. In French. Cartan proves again that a semisimple algebra over the complex numbers is a product of matrix algebras, and he does the same over the real numbers, where the quaternions also occur. This entry is the first part, B1-B64. The second part is pages B65-B99 of volume 12, number 2 (doi 10.5802/afst.146).
- [A general Wedderburn theorem](https://doi.org/10.1073/pnas.54.6.1513) - Marc A. Rieffel, 1965, article (free), Proceedings of the National Academy of Sciences of the United States of America. A one-page proof that a simple ring acts on each of its nonzero left ideals L as the full ring of endomorphisms of L over End(L). Wedderburn's theorem follows at once.
- [Über lineare Substitutionen und bilineare Formen](https://doi.org/10.1515/crll.1878.84.1) - Ferdinand Georg Frobenius, 1878, article, Journal für die reine und angewandte Mathematik. Proves the Cayley-Hamilton theorem for each size, and brings in the polynomial of least degree that kills a matrix. It also shows that the division algebras of finite dimension over the real numbers are the real numbers, the complex numbers and the quaternions.
- [Ueber Systeme höherer complexer Zahlen](https://doi.org/10.1007/BF01443450) - Theodor Molien, 1893, article, Mathematische Annalen. In German. Molien proves that a simple algebra of finite dimension over the complex numbers is a full matrix algebra, and he separates a general algebra into a semisimple part and a nilpotent part. The volume is dated 1893; the issue appeared in 1892.
- [Beweis des Satzes, dass diejenigen endlichen linearen Substitutionsgruppen, in welchen einige durchgehends verschwindende Coefficienten auftreten, intransitiv sind](https://doi.org/10.1007/BF01476165) - Heinrich Maschke, 1899, article, Mathematische Annalen. In German. Maschke shows that a finite group of linear substitutions with complex coefficients that leaves a subspace invariant also leaves a complement invariant, so each such representation is a sum of irreducible ones.
- [On Hypercomplex Numbers](https://doi.org/10.1112/plms/s2-6.1.77) - Joseph Henry Maclagan Wedderburn, 1908, article, Proceedings of the London Mathematical Society. Wedderburn proves that a finite-dimensional semisimple algebra over a field is a product of matrix algebras over division algebras, and that each finite-dimensional algebra is a semisimple one extended by a nilpotent ideal.
- [Zur Theorie der hyperkomplexen Zahlen](https://doi.org/10.1007/BF02952526) - Emil Artin, 1927, article, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg. In German. Artin replaces the finite dimension of Wedderburn's algebras by both chain conditions on left ideals, the maximum and the minimum condition, and proves that a simple ring with these conditions is a matrix ring over a division ring, and that a semisimple one is a finite product of such rings. Hopkins showed in 1939 that the minimum condition is enough.
- [Rings With Minimal Condition for Left Ideals](https://doi.org/10.2307/1968951) - Charles Hopkins, 1939, article, Annals of Mathematics. Hopkins shows that a ring with identity and the minimum condition on left ideals also satisfies the maximum condition, so Artin's theory of rings needs only the minimum condition.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 12. The Jacobson radical and Nakayama's lemma

[Read the chapter online](https://math3.tamnd.com/read/a6/jacobson-radical/).

Key ideas: Jacobson radical, nil ideal, nilpotent ideal, Nakayama's lemma, primitive idempotent, principal indecomposable module.

- [Rings and Categories of Modules](https://doi.org/10.1007/978-1-4612-4418-9) - Frank W. Anderson and Kent R. Fuller, 1992, book, Springer. A graduate text on modules over rings that are not commutative. It covers semisimple and Artinian rings, injective and projective modules, and Morita equivalence, in the language of categories.
- [A First Course in Noncommutative Rings](https://doi.org/10.1007/978-1-4419-8616-0) - T. Y. Lam, 2001, book, Springer. A graduate text on rings that are not commutative. It covers the Jacobson radical, semisimple and Artinian rings, representations of groups, local and semilocal rings, and the Krull-Schmidt theorem.
- [On rings which satisfy the minimum condition for the right-hand ideals](https://www.numdam.org/item/CM_1940__7__214_0/) - Jakob Levitzki, 1940, article (free), Compositio Mathematica. Shows, at the same time as Hopkins, that a ring with the minimum condition on one-sided ideals and an identity also satisfies the maximum condition. Volume 7 is often dated 1939.
- [Rings With Minimal Condition for Left Ideals](https://doi.org/10.2307/1968951) - Charles Hopkins, 1939, article, Annals of Mathematics. Hopkins shows that a ring with identity and the minimum condition on left ideals also satisfies the maximum condition, so Artin's theory of rings needs only the minimum condition.
- [The Radical and Semi-Simplicity for Arbitrary Rings](https://doi.org/10.2307/2371731) - Nathan Jacobson, 1945, article, American Journal of Mathematics. Defines the radical of an arbitrary ring by quasi-regular elements. For a ring with identity it is the intersection of the maximal right ideals, and the left and right radicals agree. A ring is semisimple in this sense when its radical is 0.
- [On Maximally Central Algebras](https://doi.org/10.1017/S0027763000010114) - Gorô Azumaya, 1951, article, Nagoya Mathematical Journal. Introduces the algebras now called Azumaya algebras. Nakayama's lemma for noncommutative rings appears here, as Nakayama's note of the same year says.
- [A Remark on Finitely Generated Modules](https://doi.org/10.1017/S0027763000012265) - Tadasi Nakayama, 1951, article, Nagoya Mathematical Journal. States the lemma that a finitely generated module M with JM = M over the radical J is 0, for noncommutative rings, and credits Krull and Azumaya with earlier forms.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 13. Central simple algebras and the Brauer group

[Read the chapter online](https://math3.tamnd.com/read/a6/central-simple-algebras/).

Key ideas: quaternion algebra, norm of a quaternion, central simple algebra, division algebra, Skolem-Noether theorem, centralizer of a subalgebra, double centralizer theorem, Brauer equivalence and 3 more.

- [A First Course in Noncommutative Rings](https://doi.org/10.1007/978-1-4419-8616-0) - T. Y. Lam, 2001, book, Springer. A graduate text on rings that are not commutative. It covers the Jacobson radical, semisimple and Artinian rings, representations of groups, local and semilocal rings, and the Krull-Schmidt theorem.
- [A theorem on finite algebras](https://doi.org/10.1090/S0002-9947-1905-1500717-7) - J. H. Maclagan-Wedderburn, 1905, article (free), Transactions of the American Mathematical Society. Proves that a finite division algebra is commutative, so that each finite division ring is a field.
- [On quaternions; or on a new system of imaginaries in algebra](https://doi.org/10.1080/14786444408644923) - William Rowan Hamilton, 1844, article, The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science. The first part of the series of papers in which Hamilton published the quaternions, with the rules for the products of the units i, j and k.
- [Über lineare Substitutionen und bilineare Formen](https://doi.org/10.1515/crll.1878.84.1) - Ferdinand Georg Frobenius, 1878, article, Journal für die reine und angewandte Mathematik. Proves the Cayley-Hamilton theorem for each size, and brings in the polynomial of least degree that kills a matrix. It also shows that the division algebras of finite dimension over the real numbers are the real numbers, the complex numbers and the quaternions.
- **Zur Theorie der assoziativen Zahlensysteme** - Thoralf Skolem, 1927, article, Skrifter utgit av Det Norske Videnskaps-Akademi i Oslo, I. Matematisk-naturvidenskapelig Klasse. In German. Studies associative algebras over a field, and proves that an isomorphism between two simple subalgebras of a central simple algebra comes from an inner automorphism.
- [Über Systeme hyperkomplexer Zahlen](https://doi.org/10.1007/BF01187754) - Richard Brauer, 1929, article, Mathematische Zeitschrift. In German. Defines the classes of central simple algebras over a field and the group that the tensor product makes of them, now the Brauer group, and studies the fields that split an algebra.
- [Über die Kommutativität endlicher Schiefkörper](https://doi.org/10.1007/BF02941019) - Ernst Witt, 1931, article, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg. In German. A proof on one page that a finite division ring is commutative, by the class equation of its group of units and the cyclotomic polynomials.
- [Beweis eines Hauptsatzes in der Theorie der Algebren](https://doi.org/10.1515/crll.1932.167.399) - Richard Brauer, Helmut Hasse and others, 1932, article, Journal für die reine und angewandte Mathematik. In German. Proves that each central division algebra over a number field is a cyclic algebra, with the local and global theory of Hasse.
- [Nichtkommutative Algebra](https://doi.org/10.1007/BF01474591) - Emmy Noether, 1933, article, Mathematische Zeitschrift. In German. Builds the theory of simple algebras, crossed products and splitting fields with modules, and proves again that the automorphisms of a central simple algebra are inner.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 14. Morita equivalence

[Read the chapter online](https://math3.tamnd.com/read/a6/morita-equivalence/).

Key ideas: Morita equivalence, generator of a module category, progenerator, basic algebra.

- **Algebraic K-Theory** - Hyman Bass, 1968, book, W. A. Benjamin. A book on the groups K_0 and K_1 of rings. Chapter II gives the Morita theorems in the form with progenerators and pairs of bimodules, which later books follow.
- [Rings and Categories of Modules](https://doi.org/10.1007/978-1-4612-4418-9) - Frank W. Anderson and Kent R. Fuller, 1992, book, Springer. A graduate text on modules over rings that are not commutative. It covers semisimple and Artinian rings, injective and projective modules, and Morita equivalence, in the language of categories.
- [Lectures on Modules and Rings](https://doi.org/10.1007/978-1-4612-0525-8) - T. Y. Lam, 1999, book, Springer. A graduate text with many examples and exercises. It covers free, projective, injective and flat modules, rings of quotients, and Morita theory.
- [Des catégories abéliennes](https://doi.org/10.24033/bsmf.1583) - Peter Gabriel, 1962, article (free), Bulletin de la Société Mathématique de France. The thesis of Gabriel on abelian categories. It shows that an abelian category with all direct sums and a small projective generator is equivalent to a category of modules.
- **Duality for modules and its applications to the theory of rings with minimum condition** - Kiiti Morita, 1958, article, Science Reports of the Tokyo Kyoiku Daigaku, Section A. Studies dualities and equivalences between categories of modules. Proves that an equivalence of module categories comes from a bimodule that is a progenerator on both sides, and applies this to rings with a minimum condition.
- [The full imbedding theorem](https://doi.org/10.2307/2373027) - Barry Mitchell, 1964, article, American Journal of Mathematics. Proves that every small abelian category has an exact, full and faithful functor into a category of modules over a ring.
- [Unzerlegbare Darstellungen I](https://doi.org/10.1007/BF01298413) - Peter Gabriel, 1972, article, Manuscripta Mathematica. Introduces representations of quivers and proves that a connected quiver has finitely many indecomposable representations exactly when its graph is a Dynkin diagram of type A, D or E.
- **The Morita Theorems** - Hyman Bass, 1962, report, University of Oregon. Lecture notes, never published as a paper. They give several proofs of the equivalence theorem of Morita, with progenerators and the pair of bimodules that later books use.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Courses

- [18.702 Algebra II](https://ocw.mit.edu/courses/18-702-algebra-ii-spring-2011/) - MIT OpenCourseWare, Michael Artin, Spring 2011, problems (free). The second course of Artin, on group representations, rings, factorization, modules over a ring, field extensions and Galois theory, with a reading for each lecture and nine problem sets.
- [18.712 Introduction to Representation Theory](https://ocw.mit.edu/courses/18-712-introduction-to-representation-theory-fall-2010/) - MIT OpenCourseWare, Pavel Etingof, Fall 2010, notes, problems (free). The lecture notes of Etingof and his students on semisimple algebras, characters of finite groups, Frobenius reciprocity, Schur-Weyl duality and quivers, with weekly homework from the notes.

## People

The people whose works this volume cites most, and the people chosen for it.

- [Emmy Noether](https://mathshistory.st-andrews.ac.uk/Biographies/Noether_Emmy/) - 1882 to 1935, Abstract algebra and theoretical physics. Made ideals and chain conditions the language of rings in 1921, built representation theory on modules over algebras, and linked the symmetries of a variational problem to conservation laws. Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A3](../volumes/A3-groups.md), [A4](../volumes/A4-rings.md), [A6](../volumes/A6-modules.md), [A7](../volumes/A7-commutative-algebra.md), [A8](../volumes/A8-representations-of-finite-groups.md), [A10](../volumes/A10-homological-algebra.md), [G5](../volumes/G5-algebraic-topology.md) and 2 more. Cited works: 8.
- [Georg Frobenius](https://mathshistory.st-andrews.ac.uk/Biographies/Frobenius/) - 1849 to 1917, Group theory and linear algebra. Created the character theory of finite groups, found the characters of the symmetric group, and related the prime ideals of a number field to the elements of its Galois group. Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A3](../volumes/A3-groups.md), [A4](../volumes/A4-rings.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [A8](../volumes/A8-representations-of-finite-groups.md), [N4](../volumes/N4-ordinary-differential-equations.md), [N24](../volumes/N24-integral-equations.md) and 4 more. Cited works: 15.
- [Reinhold Baer](https://mathshistory.st-andrews.ac.uk/Biographies/Baer/) - 1902 to 1979, Group theory and algebra. Proved the criterion for injective modules, studied group extensions and torsion-free abelian groups, and showed that divisible groups are direct summands of every group that contains them. Volumes: [A6](../volumes/A6-modules.md), [A10](../volumes/A10-homological-algebra.md), [G17](../volumes/G17-geometric-group-theory.md). Cited works: 4.
- [Hyman Bass](https://mathshistory.st-andrews.ac.uk/Biographies/Bass/) - Born 1932, Algebra. Built algebraic K-theory, put the Morita theorems in their standard form, made the covering theory of graphs of groups, and computed the growth of nilpotent groups. Volumes: [A6](../volumes/A6-modules.md), [A10](../volumes/A10-homological-algebra.md), [G17](../volumes/G17-geometric-group-theory.md). Cited works: 5.
- [Irving Kaplansky](https://mathshistory.st-andrews.ac.uk/Biographies/Kaplansky/) - 1917 to 2006, Algebra. Proved that every projective module is a direct sum of countably generated modules, studied elementary divisors over rings, and solved the problème des ménages. Volumes: [A4](../volumes/A4-rings.md), [A6](../volumes/A6-modules.md), [D1](../volumes/D1-discrete-mathematics.md). Cited works: 3.
- [Jean-Pierre Serre](https://mathshistory.st-andrews.ac.uk/Biographies/Serre/) - Born 1926, Algebraic geometry, number theory and representation theory. Wrote the short texts on linear representations of finite groups, local fields, semisimple Lie algebras and trees that the volumes of shelves A and T cite. Volumes: [F6](../volumes/F6-category-theory.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [A7](../volumes/A7-commutative-algebra.md), [A8](../volumes/A8-representations-of-finite-groups.md), [A9](../volumes/A9-lie-algebras.md), [A10](../volumes/A10-homological-algebra.md) and 11 more. Cited works: 14.
- [Peter Gabriel](https://www.pierre-peter-gabriel-mathematics.ch/biography/) - 1933 to 2015, Representation theory and category theory. Founded the theory of abelian categories in his thesis and classified the quivers of finite representation type by the Dynkin diagrams. Volumes: [F6](../volumes/F6-category-theory.md), [A6](../volumes/A6-modules.md), [A9](../volumes/A9-lie-algebras.md). Cited works: 3.
- [Richard Brauer](https://mathshistory.st-andrews.ac.uk/Biographies/Brauer/) - 1901 to 1977, Algebra and group representations. Created modular representation theory with Nesbitt, worked on the central simple algebras behind the Brauer group, and proved that Artin L-series are meromorphic. Volumes: [A6](../volumes/A6-modules.md), [A8](../volumes/A8-representations-of-finite-groups.md), [A10](../volumes/A10-homological-algebra.md), [T2](../volumes/T2-algebraic-number-theory.md). Cited works: 5.
- [Samuel Eilenberg](https://mathshistory.st-andrews.ac.uk/Biographies/Eilenberg/) - 1913 to 1998, Algebraic topology, homological algebra and category theory. Founded category theory with Mac Lane, wrote Homological Algebra with Cartan, and gave the axioms of homology with Steenrod. Volumes: [F6](../volumes/F6-category-theory.md), [F14](../volumes/F14-monoidal-categories.md), [A6](../volumes/A6-modules.md), [A10](../volumes/A10-homological-algebra.md), [N20](../volumes/N20-geometric-measure-theory.md), [G5](../volumes/G5-algebraic-topology.md). Cited works: 10.
- [Saunders Mac Lane](https://mathshistory.st-andrews.ac.uk/Biographies/MacLane/) - 1909 to 2005, Category theory and homological algebra. Introduced categories, functors and natural transformations with Eilenberg in 1945, and wrote Homology, Categories for the Working Mathematician and, with Moerdijk, Sheaves in Geometry and Logic. Volumes: [F6](../volumes/F6-category-theory.md), [F14](../volumes/F14-monoidal-categories.md), [A6](../volumes/A6-modules.md), [A10](../volumes/A10-homological-algebra.md), [G5](../volumes/G5-algebraic-topology.md). Cited works: 8.
- [Charles Hermite](https://mathshistory.st-andrews.ac.uk/Biographies/Hermite/) - 1822 to 1901, Number theory, algebra and analysis. Proved that e is transcendental, solved the quintic equation with elliptic modular functions, and studied the forms with conjugate symmetry that carry his name. Volumes: [A2](../volumes/A2-advanced-linear-algebra.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [G12](../volumes/G12-lie-groups.md), [T2](../volumes/T2-algebraic-number-theory.md), [T8](../volumes/T8-diophantine-approximation.md), [C7](../volumes/C7-combinatorial-optimization.md). Cited works: 6.
- [Emil Artin](https://mathshistory.st-andrews.ac.uk/Biographies/Artin/) - 1898 to 1962, Algebra and algebraic number theory. Gave Galois theory its form through linear algebra in his 1944 notes, built the theory of braids, and defined the L-series with group characters that the number theory volumes use. Volumes: [F14](../volumes/F14-monoidal-categories.md), [A3](../volumes/A3-groups.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [A8](../volumes/A8-representations-of-finite-groups.md), [N5](../volumes/N5-complex-analysis.md), [N16](../volumes/N16-ergodic-theory.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md) and 6 more. Cited works: 12.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Algebra/Module` (`Projective.lean`, `Injective.lean`), `Mathlib/LinearAlgebra/TensorProduct`, `Mathlib/RingTheory/Flat`, `Mathlib/RingTheory/SimpleModule` (`WedderburnArtin.lean`), `Mathlib/RingTheory/Artinian`, `Mathlib/RingTheory/Jacobson`, `Mathlib/Algebra/BrauerGroup`, `Mathlib/Algebra/Azumaya`, `Mathlib/RingTheory/Morita`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `185b47e`, 27 December 2026, release v0.1.62. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
