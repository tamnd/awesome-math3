# F6 Category Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/F6-category-theory.md).

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F6

Undergraduate, year 3. Status: released. Size: 450 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/f6/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/F6-category-theory.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/F6-category-theory.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/F6-category-theory-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/F6-category-theory-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [A4 Rings](../volumes/A4-rings.md), [G1 Topology](../volumes/G1-topology.md).

Read next: [F10 Topos Theory](../volumes/F10-topos-theory.md), [F14 Monoidal Categories](../volumes/F14-monoidal-categories.md), [F15 History of Modern Mathematics](../volumes/F15-history-of-modern-mathematics.md), [A10 Homological Algebra](../volumes/A10-homological-algebra.md), [G13 Schemes](../volumes/G13-schemes.md).

## Why read it

The same constructions return in algebra, topology and logic: products, quotients, free objects, duals. Category theory names them once, so you prove a fact once and use it everywhere; it is the language of A10, G13 and most of research mathematics.

**Milestone.** Freyd's general adjoint functor theorem, with its uses: free groups, abelianization and the Stone-Čech compactification as left adjoints.

## Start here

The books that most chapters of this volume cite.

- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, book, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, book (free), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Basic Category Theory](https://arxiv.org/abs/1612.09375) - Tom Leinster, 2014, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781107360068). A short first course on categories, adjunctions, representables and limits. The author put the text on arXiv under a free licence in 2016.
- [Abelian Categories: An Introduction to the Theory of Functors](http://www.tac.mta.ca/tac/reprints/articles/3/tr3abs.html) - Peter Freyd, 1964, book (free), Harper and Row. The first book on abelian categories. It proves the general adjoint functor theorem. Reprinted in Reprints in Theory and Applications of Categories 3 (2003).
- **Topologie algébrique et théorie des faisceaux** - Roger Godement, 1958, book, Hermann. In French. A book on sheaf cohomology. Its appendix uses a functor with two natural transformations that satisfy the monad laws, which Godement calls the standard construction, to build resolutions of sheaves.

## Chapters

### 1. Categories from groups, rings, spaces and orders

[Read the chapter online](https://math3.tamnd.com/read/f6/categories/).

Key ideas: category, morphism, identity morphism, hom-set, commutative diagram, monoid, preorder, category of matrices and 15 more.

- [Basic Category Theory](https://arxiv.org/abs/1612.09375) - Tom Leinster, 2014, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781107360068). A short first course on categories, adjunctions, representables and limits. The author put the text on arXiv under a free licence in 2016.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, book (free), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, book, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [General theory of natural equivalences](https://doi.org/10.1090/S0002-9947-1945-0013131-6) - Samuel Eilenberg and Saunders Mac Lane, 1945, article (free), Transactions of the American Mathematical Society. The paper that defined categories, functors and natural transformations, to make precise the sense in which the map from a vector space to its double dual is natural.
- [Duality for groups](https://doi.org/10.1090/S0002-9904-1950-09427-0) - Saunders Mac Lane, 1950, article (free), Bulletin of the American Mathematical Society. States facts about groups by their homomorphisms alone, so that each statement has a dual with the arrows reversed; the first use of the duality principle of categories.
- [Homotopy is not concrete](https://doi.org/10.1007/BFb0058516) - Peter Freyd, 1970, chapter, The Steenrod Algebra and its Applications: A Conference to Celebrate N. E. Steenrod's Sixtieth Birthday, Lecture Notes in Mathematics 168. Proves that the homotopy category of pointed spaces has no faithful functor to the category of sets.
- [A group epimorphism is surjective](https://doi.org/10.1080/00029890.1970.11992448) - Carl E. Linderholm, 1970, article, The American Mathematical Monthly. A short proof that the epimorphisms of the category of groups are the surjective homomorphisms, by an action of the group on the cosets with one extra point.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 2. Functors and natural transformations

[Read the chapter online](https://math3.tamnd.com/read/f6/functors/).

Key ideas: functor, forgetful functor, free functor, contravariant functor, hom-functor, faithful functor, full functor, fully faithful functor and 6 more.

- [Basic Category Theory](https://arxiv.org/abs/1612.09375) - Tom Leinster, 2014, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781107360068). A short first course on categories, adjunctions, representables and limits. The author put the text on arXiv under a free licence in 2016.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, book (free), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, book, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [General theory of natural equivalences](https://doi.org/10.1090/S0002-9947-1945-0013131-6) - Samuel Eilenberg and Saunders Mac Lane, 1945, article (free), Transactions of the American Mathematical Society. The paper that defined categories, functors and natural transformations, to make precise the sense in which the map from a vector space to its double dual is natural.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 3. Equivalences of categories

[Read the chapter online](https://math3.tamnd.com/read/f6/equivalences/).

Key ideas: isomorphism of categories, equivalence of categories, essentially surjective, skeletal category, skeleton, dual equivalence.

- [Basic Category Theory](https://arxiv.org/abs/1612.09375) - Tom Leinster, 2014, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781107360068). A short first course on categories, adjunctions, representables and limits. The author put the text on arXiv under a free licence in 2016.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, book (free), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Rings and Categories of Modules](https://doi.org/10.1007/978-1-4612-4418-9) - Frank W. Anderson and Kent R. Fuller, 1992, book, Springer. A graduate text on modules over rings that are not commutative. It covers semisimple and Artinian rings, injective and projective modules, and Morita equivalence, in the language of categories.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, book, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [The theory of representations for Boolean algebras](https://doi.org/10.1090/S0002-9947-1936-1501865-8) - Marshall H. Stone, 1936, article (free), Transactions of the American Mathematical Society. Proves that every Boolean algebra is isomorphic to an algebra of sets, and studies Boolean algebras as rings in which each element is its own square.
- [Applications of the theory of Boolean rings to general topology](https://doi.org/10.1090/S0002-9947-1937-1501905-7) - Marshall H. Stone, 1937, article (free), Transactions of the American Mathematical Society. Studies the rings of continuous functions on compact spaces, and proves that an algebra of continuous functions that contains the constants and separates points is dense, the first form of the Stone-Weierstrass theorem.
- [General theory of natural equivalences](https://doi.org/10.1090/S0002-9947-1945-0013131-6) - Samuel Eilenberg and Saunders Mac Lane, 1945, article (free), Transactions of the American Mathematical Society. The paper that defined categories, functors and natural transformations, to make precise the sense in which the map from a vector space to its double dual is natural.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 4. The Yoneda lemma

[Read the chapter online](https://math3.tamnd.com/read/f6/yoneda/).

Key ideas: presheaf, representable functor, Yoneda lemma, Yoneda embedding, universal element, universal property, category of elements.

- [Basic Concepts of Enriched Category Theory](http://www.tac.mta.ca/tac/reprints/articles/10/tr10.pdf) - G. M. Kelly, 1982, book (free), Cambridge University Press. The standard account of categories whose hom-sets are objects of a monoidal category. It was reprinted in 2005 as Reprints in Theory and Applications of Categories 10, free online.
- [Basic Category Theory](https://arxiv.org/abs/1612.09375) - Tom Leinster, 2014, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781107360068). A short first course on categories, adjunctions, representables and limits. The author put the text on arXiv under a free licence in 2016.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, book (free), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, book, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [On the theory of groups, as depending on the symbolic equation θ^n = 1](https://doi.org/10.1080/14786445408647421) - Arthur Cayley, 1854, article, The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science. The first definition of an abstract finite group, as a set of symbols closed under an associative product. It gives the first multiplication tables of groups, finds the two groups of order 4, and shows that there are exactly two groups of order 6.
- **On the homology theory of modules** - Nobuo Yoneda, 1954, article, Journal of the Faculty of Science, University of Tokyo, Section I. Studies the groups Ext of modules by classes of extensions, without resolutions. The lemma that carries Yoneda's name appeared in this setting, for the functors of modules to abelian groups.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 5. Limits and colimits

[Read the chapter online](https://math3.tamnd.com/read/f6/limits/).

Key ideas: terminal object, initial object, product in a category, coproduct, equalizer, coequalizer, pullback square, pushout square and 11 more.

- [Basic Category Theory](https://arxiv.org/abs/1612.09375) - Tom Leinster, 2014, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781107360068). A short first course on categories, adjunctions, representables and limits. The author put the text on arXiv under a free licence in 2016.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, book (free), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- **Foundations of Algebraic Topology** - Samuel Eilenberg and Norman Steenrod, 1952, book, Princeton University Press. The axioms for homology theories. It treats inverse and direct limits of groups and of spaces, and builds Čech homology as an inverse limit over the open covers of a space.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, book, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Adjoint functors](https://doi.org/10.1090/S0002-9947-1958-0131451-0) - Daniel M. Kan, 1958, article (free), Transactions of the American Mathematical Society. The paper that introduced adjoint functors. It defines the direct and inverse limits of a functor from any small category, and describes them as adjoints of the diagonal functor.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 6. Adjunctions

[Read the chapter online](https://math3.tamnd.com/read/f6/adjunctions/).

Key ideas: adjunction, left adjoint, right adjoint, unit of an adjunction, counit of an adjunction, triangle identities, universal arrow, reflective subcategory and 2 more.

- [Abelian Categories: An Introduction to the Theory of Functors](http://www.tac.mta.ca/tac/reprints/articles/3/tr3abs.html) - Peter Freyd, 1964, book (free), Harper and Row. The first book on abelian categories. It proves the general adjoint functor theorem. Reprinted in Reprints in Theory and Applications of Categories 3 (2003).
- [Basic Category Theory](https://arxiv.org/abs/1612.09375) - Tom Leinster, 2014, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781107360068). A short first course on categories, adjunctions, representables and limits. The author put the text on arXiv under a free licence in 2016.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, book (free), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, book, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Galois connexions](https://doi.org/10.1090/S0002-9947-1944-0010555-7) - Øystein Ore, 1944, article (free), Transactions of the American Mathematical Society. Names and studies Galois connections between partially ordered sets, with their closure operators and closed elements.
- [Adjoint functors](https://doi.org/10.1090/S0002-9947-1958-0131451-0) - Daniel M. Kan, 1958, article (free), Transactions of the American Mathematical Society. The paper that introduced adjoint functors. It defines the direct and inverse limits of a functor from any small category, and describes them as adjoints of the diagonal functor.
- [Adjointness in foundations](https://doi.org/10.1111/j.1746-8361.1969.tb01194.x) - F. William Lawvere, 1969, article, Dialectica. Reads the quantifiers of logic as the adjoints of substitution, and argues that adjointness is a basic notion of the foundations of mathematics.
- [Homotopy is not concrete](https://doi.org/10.1007/BFb0058516) - Peter Freyd, 1970, chapter, The Steenrod Algebra and its Applications: A Conference to Celebrate N. E. Steenrod's Sixtieth Birthday, Lecture Notes in Mathematics 168. Proves that the homotopy category of pointed spaces has no faithful functor to the category of sets.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 7. The adjoint functor theorems

[Read the chapter online](https://math3.tamnd.com/read/f6/adjoint-functor-theorems/).

Key ideas: weakly initial set, comma category, solution set condition, general adjoint functor theorem, subobject, well-powered category, coseparating set, special adjoint functor theorem.

- [Abelian Categories: An Introduction to the Theory of Functors](http://www.tac.mta.ca/tac/reprints/articles/3/tr3abs.html) - Peter Freyd, 1964, book (free), Harper and Row. The first book on abelian categories. It proves the general adjoint functor theorem. Reprinted in Reprints in Theory and Applications of Categories 3 (2003).
- [Basic Category Theory](https://arxiv.org/abs/1612.09375) - Tom Leinster, 2014, book (free), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781107360068). A short first course on categories, adjunctions, representables and limits. The author put the text on arXiv under a free licence in 2016.
- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, book (free), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, book, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Adjoint functors](https://doi.org/10.1090/S0002-9947-1958-0131451-0) - Daniel M. Kan, 1958, article (free), Transactions of the American Mathematical Society. The paper that introduced adjoint functors. It defines the direct and inverse limits of a functor from any small category, and describes them as adjoints of the diagonal functor.
- [Infinite Boolean polynomials I](https://doi.org/10.4064/fm-54-3-229-250) - Haim Gaifman, 1964, article (free), Fundamenta Mathematicae. Proves, independently of Hales, that there is no free complete Boolean algebra on countably many generators. Errata in Fundamenta Mathematicae 57 (1965), 117.
- [On the non-existence of free complete Boolean algebras](https://doi.org/10.4064/fm-54-1-45-66) - Alfred W. Hales, 1964, article (free), Fundamenta Mathematicae. Proves, independently of Gaifman, that complete Boolean algebras generated by countably many elements can be as large as any cardinal, so that the free complete Boolean algebra on countably many generators does not exist.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 8. Monads and their algebras

[Read the chapter online](https://math3.tamnd.com/read/f6/monads/).

Key ideas: monad, comonad, algebra for a monad, Kleisli category, Eilenberg-Moore category, comparison functor, split coequalizer, monadic functor and 1 more.

- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, book (free), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- **Topologie algébrique et théorie des faisceaux** - Roger Godement, 1958, book, Hermann. In French. A book on sheaf cohomology. Its appendix uses a functor with two natural transformations that satisfy the monad laws, which Godement calls the standard construction, to build resolutions of sheaves.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, book, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Adjoint functors and triples](https://doi.org/10.1215/ijm/1256068141) - Samuel Eilenberg and John C. Moore, 1965, article (free), Illinois Journal of Mathematics. Shows that every adjunction gives a monad, called a triple there, and that every monad comes from an adjunction through the category of its algebras.
- [Every standard construction is induced by a pair of adjoint functors](https://doi.org/10.1090/S0002-9939-1965-0177024-4) - Heinrich Kleisli, 1965, article (free), Proceedings of the American Mathematical Society. Builds the category whose morphisms from X to Y are the morphisms from X to TY, and an adjunction through it that gives back the monad T.
- [A triple theoretic construction of compact algebras](https://doi.org/10.1007/BFb0083083) - Ernest G. Manes, 1969, chapter, Seminar on Triples and Categorical Homology Theory. Shows that the algebras for the ultrafilter monad on sets are the compact Hausdorff spaces.
- [Notions of computation and monads](https://doi.org/10.1016/0890-5401(91)90052-4) - Eugenio Moggi, 1991, article, Information and Computation. Models effects of programs, such as exceptions, state and nondeterminism, by strong monads, and reads a program from A to B as a morphism of the Kleisli category.
- [Monads for functional programming](https://doi.org/10.1007/3-540-59451-5_2) - Philip Wadler, 1995, chapter, Advanced Functional Programming. Lecture notes that teach monads to programmers through an evaluator with exceptions, state and output, written with bind and return.
- [Triples, algebras and cohomology](http://www.tac.mta.ca/tac/reprints/articles/2/tr2abs.html) - Jonathan Mock Beck, 1967, thesis (free), Columbia University. The PhD thesis that proves the monadicity theorem with split coequalizers. Reprinted in Reprints in Theory and Applications of Categories 2 (2003).
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 9. Additive and abelian categories

[Read the chapter online](https://math3.tamnd.com/read/f6/abelian-categories/).

Key ideas: zero object, zero morphism, preadditive category, biproduct, additive category, additive functor, kernel of a morphism, cokernel and 7 more.

- [Abelian Categories: An Introduction to the Theory of Functors](http://www.tac.mta.ca/tac/reprints/articles/3/tr3abs.html) - Peter Freyd, 1964, book (free), Harper and Row. The first book on abelian categories. It proves the general adjoint functor theorem. Reprinted in Reprints in Theory and Applications of Categories 3 (2003).
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, book, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Duality for groups](https://doi.org/10.1090/S0002-9904-1950-09427-0) - Saunders Mac Lane, 1950, article (free), Bulletin of the American Mathematical Society. States facts about groups by their homomorphisms alone, so that each statement has a dual with the arrows reversed; the first use of the duality principle of categories.
- [Exact categories and duality](https://doi.org/10.1090/S0002-9947-1955-0074407-6) - David A. Buchsbaum, 1955, article (free), Transactions of the American Mathematical Society. Buchsbaum's thesis work. It sets axioms for a category with kernels, cokernels and exact sequences, which he calls an exact category, and proves a duality principle for them.
- [Sur quelques points d'algèbre homologique](https://doi.org/10.2748/tmj/1178244839) - Alexander Grothendieck, 1957, article (free), Tôhoku Mathematical Journal (2). In French, in two parts. The paper that gives the name abelian category, states the axioms AB3 to AB5 on infinite sums and filtered colimits, and uses them to build derived functors of sheaves.
- [The full imbedding theorem](https://doi.org/10.2307/2373027) - Barry Mitchell, 1964, article, American Journal of Mathematics. Proves that every small abelian category has an exact, full and faithful functor into a category of modules over a ring.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 10. Monoidal and cartesian closed categories

[Read the chapter online](https://math3.tamnd.com/read/f6/monoidal-closed/).

Key ideas: monoidal category, unit object, coherence theorem, monoidal functor, braided monoidal category, symmetric monoidal category, monoid object, closed monoidal category and 3 more.

- **Introduction to Higher Order Categorical Logic** - J. Lambek and P. J. Scott, 1986, book, Cambridge University Press. Part I shows that the typed λ-calculi with products are the internal languages of the cartesian closed categories, and Part II treats toposes as models of higher-order logic.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, book, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Natural associativity and commutativity](https://hdl.handle.net/1911/62865) - Saunders Mac Lane, 1963, article (free), Rice University Studies. Defines categories with a natural associative and commutative product, gives the pentagon and the hexagon, and proves that these conditions make every diagram of the structure maps commute. Reprinted in Saunders Mac Lane, Selected Papers, Springer 1979, pages 415-433, DOI 10.1007/978-1-4615-7831-4_19.
- [Closed categories](https://doi.org/10.1007/978-3-642-99902-4_22) - Samuel Eilenberg and G. M. Kelly, 1966, chapter, Proceedings of the Conference on Categorical Algebra, La Jolla 1965. Defines closed and monoidal closed categories, in which the morphisms between two objects form an object of the category, and begins the theory of categories enriched over such a category.
- [Adjointness in foundations](https://doi.org/10.1111/j.1746-8361.1969.tb01194.x) - F. William Lawvere, 1969, article, Dialectica. Reads the quantifiers of logic as the adjoints of substitution, and argues that adjointness is a basic notion of the foundations of mathematics.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 11. Kan extensions

[Read the chapter online](https://math3.tamnd.com/read/f6/kan-extensions/).

Key ideas: left Kan extension, right Kan extension, pointwise Kan extension, density theorem, coend.

- [Category Theory in Context](https://emilyriehl.github.io/files/context.pdf) - Emily Riehl, 2016, book (free), Dover Publications. A first course in category theory with many examples from algebra and topology. The author gives the full text as a free PDF.
- [Lokal präsentierbare Kategorien](https://doi.org/10.1007/BFb0059396) - Peter Gabriel and Friedrich Ulmer, 1971, book, Springer. A book in German on locally presentable categories. Its chapters on Kan extensions, pages 24-37, and on dense functors, pages 38-44, treat the extensions of this chapter and the density of the representable presheaves.
- [Categories for the Working Mathematician](https://doi.org/10.1007/978-1-4757-4721-8) - Saunders Mac Lane, 1998, book, Springer. The classic text on category theory, by one of its two founders. The second edition adds chapters on symmetric monoidal categories, abelian categories and higher categories.
- [Adjoint functors](https://doi.org/10.1090/S0002-9947-1958-0131451-0) - Daniel M. Kan, 1958, article (free), Transactions of the American Mathematical Society. The paper that introduced adjoint functors. It defines the direct and inverse limits of a functor from any small category, and describes them as adjoints of the diagonal functor.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 12. Presheaves and sheaves on a topological space

[Read the chapter online](https://math3.tamnd.com/read/f6/sheaves/).

Key ideas: category of open sets, section of a presheaf, restriction map, sheaf, gluing axiom, stalk, germ, étalé space and 6 more.

- **Topologie algébrique et théorie des faisceaux** - Roger Godement, 1958, book, Hermann. In French. A book on sheaf cohomology. Its appendix uses a functor with two natural transformations that satisfy the monad laws, which Godement calls the standard construction, to build resolutions of sheaves.
- [Sheaf Theory](https://doi.org/10.1017/CBO9780511661761) - B. R. Tennison, 1975, book, Cambridge University Press. A short introduction to sheaves on topological spaces. It defines presheaves, sheaves, stalks and étalé spaces, builds the sheaf associated with a presheaf, and goes on to sheaf cohomology.
- **Sheaves in Geometry and Logic: A First Introduction to Topos Theory** - Saunders Mac Lane and Ieke Moerdijk, 1992, book, Springer. An introduction to topos theory. Chapter II treats sheaves of sets on a topological space, with germs, stalks, étalé spaces, sheafification and the direct and inverse image.
- [L'anneau d'homologie d'une représentation](https://zbmath.org/?q=an:0060.40801) - Jean Leray, 1946, article (free), Comptes rendus hebdomadaires des séances de l'Académie des Sciences. In French. One of the notes in which Leray introduced sheaves (faisceaux) and spectral sequences to study the homology of a continuous map. His sheaves assign modules to the closed sets of a space.
- [Faisceaux algébriques cohérents](https://doi.org/10.2307/1969915) - Jean-Pierre Serre, 1955, article, Annals of Mathematics. In French. Founds the theory of coherent sheaves on algebraic varieties, and asks whether every finitely generated projective module over a polynomial ring over a field is free.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 13. Category theory in Mathlib

[Read the chapter online](https://math3.tamnd.com/read/f6/mathlib/).

Key ideas: bundled category.

- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, article (free), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Courses

- [18.S097 Applied Category Theory](https://ocw.mit.edu/courses/18-s097-applied-category-theory-january-iap-2019/) - MIT OpenCourseWare, David I. Spivak and Brendan Fong, January IAP 2019, book, problems, video (free). Lecture videos, the Seven Sketches textbook and three problem sets on orders and adjunctions, monoidal preorders and enrichment, functors and limits, profunctors, monoidal categories, props, operads and sheaves.
- [Applied Category Theory Course](https://math.ucr.edu/home/baez/act_course/) - Online course, John Baez, notes, problems (free). 77 online lectures with puzzles on the first four chapters of Seven Sketches, from Galois connections and enriched categories to functors, Kan extensions, monoidal categories, string diagrams and compact closed categories.
- [C2.7 Category Theory](https://courses.maths.ox.ac.uk/course/view.php?id=6124) - University of Oxford, Andre Henriques, Michaelmas 2025-26, notes, problems (free). Lecture notes and problem sheets on categories, functors, equivalences, adjunctions, representables and the Yoneda lemma, limits and colimits, and monads with the Barr-Beck theorem.

## People

The people whose works this volume cites most, and the people chosen for it.

- [Saunders Mac Lane](https://mathshistory.st-andrews.ac.uk/Biographies/MacLane/) - 1909 to 2005, Category theory and homological algebra. Introduced categories, functors and natural transformations with Eilenberg in 1945, and wrote Homology, Categories for the Working Mathematician and, with Moerdijk, Sheaves in Geometry and Logic. Volumes: [F6](../volumes/F6-category-theory.md), [F14](../volumes/F14-monoidal-categories.md), [A6](../volumes/A6-modules.md), [A10](../volumes/A10-homological-algebra.md), [G5](../volumes/G5-algebraic-topology.md). Cited works: 8.
- [Samuel Eilenberg](https://mathshistory.st-andrews.ac.uk/Biographies/Eilenberg/) - 1913 to 1998, Algebraic topology, homological algebra and category theory. Founded category theory with Mac Lane, wrote Homological Algebra with Cartan, and gave the axioms of homology with Steenrod. Volumes: [F6](../volumes/F6-category-theory.md), [F14](../volumes/F14-monoidal-categories.md), [A6](../volumes/A6-modules.md), [A10](../volumes/A10-homological-algebra.md), [N20](../volumes/N20-geometric-measure-theory.md), [G5](../volumes/G5-algebraic-topology.md). Cited works: 10.
- [Arthur Cayley](https://mathshistory.st-andrews.ac.uk/Biographies/Cayley/) - 1821 to 1895, Algebra, matrices and invariant theory. Defined abstract groups by their multiplication tables, wrote the first memoir on the algebra of matrices with the Cayley-Hamilton theorem, and counted trees. Volumes: [F6](../volumes/F6-category-theory.md), [A1](../volumes/A1-linear-algebra.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A3](../volumes/A3-groups.md), [N2](../volumes/N2-multivariable-calculus.md), [N10](../volumes/N10-dynamical-systems.md), [G2](../volumes/G2-classical-geometry.md), [G17](../volumes/G17-geometric-group-theory.md) and 2 more. Cited works: 8.
- [Jean-Pierre Serre](https://mathshistory.st-andrews.ac.uk/Biographies/Serre/) - Born 1926, Algebraic geometry, number theory and representation theory. Wrote the short texts on linear representations of finite groups, local fields, semisimple Lie algebras and trees that the volumes of shelves A and T cite. Volumes: [F6](../volumes/F6-category-theory.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [A7](../volumes/A7-commutative-algebra.md), [A8](../volumes/A8-representations-of-finite-groups.md), [A9](../volumes/A9-lie-algebras.md), [A10](../volumes/A10-homological-algebra.md) and 11 more. Cited works: 14.
- [Joachim Lambek](https://en.wikipedia.org/wiki/Joachim_Lambek) - 1922 to 2014, Category theory, logic and algebra. Linked typed lambda calculus with cartesian closed categories, wrote with Philip Scott the Introduction to Higher Order Categorical Logic, and described how to program an infinite abacus. Volumes: [F5](../volumes/F5-computability.md), [F6](../volumes/F6-category-theory.md), [F7](../volumes/F7-type-theory.md), [A6](../volumes/A6-modules.md). Cited works: 3.
- [Peter Gabriel](https://www.pierre-peter-gabriel-mathematics.ch/biography/) - 1933 to 2015, Representation theory and category theory. Founded the theory of abelian categories in his thesis and classified the quivers of finite representation type by the Dynkin diagrams. Volumes: [F6](../volumes/F6-category-theory.md), [A6](../volumes/A6-modules.md), [A9](../volumes/A9-lie-algebras.md). Cited works: 3.
- **G. M. Kelly** - Volumes: [F6](../volumes/F6-category-theory.md), [F14](../volumes/F14-monoidal-categories.md). Cited works: 6.
- **Marshall H. Stone** - Volumes: [F2](../volumes/F2-logic.md), [F6](../volumes/F6-category-theory.md), [F9](../volumes/F9-forcing.md), [N3](../volumes/N3-real-analysis.md), [N7](../volumes/N7-functional-analysis.md), [N12](../volumes/N12-spectral-theory.md), [G1](../volumes/G1-topology.md). Cited works: 5.
- **Peter Freyd** - Volumes: [F6](../volumes/F6-category-theory.md). Cited works: 2.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, article (free), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/CategoryTheory` (`Yoneda.lean`, `Limits`, `Adjunction` with `Adjunction/AdjointFunctorTheorems.lean`, `Monad`, `Abelian`, `Monoidal`, `Closed`, `Sites`), `Mathlib/Topology/Category`.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `87d30a7`, 27 December 2026, release v0.1.60. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
