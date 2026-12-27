# F7 Type Theory

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F7

Undergraduate, year 3. Status: released. Size: 435 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/f7/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/F7-type-theory.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/F7-type-theory.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/F7-type-theory-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/F7-type-theory-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [F2 Logic](../volumes/F2-logic.md), [F4 Formal Mathematics](../volumes/F4-formal-mathematics.md).

Read next: [F11 Homotopy Type Theory](../volumes/F11-homotopy-type-theory.md), [F13 Proof Theory](../volumes/F13-proof-theory.md), [F24 Large-Scale Formalization](../volumes/F24-large-scale-formalization.md).

## Why read it

Lean checks proofs because a proof is a program and a proposition is a type. This volume explains that idea from the lambda calculus to the logic of Lean, so that you know exactly what Lean trusts when it accepts your proof.

**Milestone.** Girard's theorem: every term of System F is strongly normalizing, so second-order intuitionistic logic is consistent.

## Start here

The books that most chapters of this volume cite.

- [Proofs and Types](https://www.paultaylor.eu/stable/Proofs+Types) - Jean-Yves Girard, Yves Lafont and others, 1989, book (free), Cambridge University Press. Short lectures on the simply typed calculus, the proof of weak normalization by degrees (Chapter 4), Tait's proof of strong normalization by reducibility (Chapter 6), System T and System F.
- **Lectures on the Curry-Howard Isomorphism** - Morten Heine Sørensen and Paweł Urzyczyn, 2006, book, Elsevier. A course on the correspondence of proofs and terms, with intuitionistic logic, Kripke models, normalization, the inhabitation problem and its complexity, classical logic and control operators, sequent calculus, System F and dependent types.
- **Intuitionistic Type Theory** - Per Martin-Löf, 1984, book, Bibliopolis. Notes by Giovanni Sambin of lectures given in Padua in June 1980. The type theory with dependent function types, dependent pairs and identity types, in which a proposition is the type of its proofs.
- **Combinatory Logic, Volume I** - Haskell B. Curry and Robert Feys, 1958, book, North-Holland. The treatise on combinatory logic and the λ-calculus. It gives the definition of substitution with renaming by cases that most later books use, and it states the standardization theorem.
- [Lambda-Calculus and Combinators: An Introduction](https://doi.org/10.1017/CBO9780511809835) - J. Roger Hindley and Jonathan P. Seldin, 2008, book, Cambridge University Press. A textbook of the λ-calculus and combinatory logic at the level of this chapter, with substitution, reduction, the Church-Rosser theorem and simple types.

## Chapters

### 1. The untyped λ-calculus

[Read the chapter online](https://math3.tamnd.com/read/f7/untyped-lambda/).

Key ideas: pure λ-term, capture-avoiding substitution, de Bruijn index, η-reduction, βη-conversion, weakly normalizing, strongly normalizing, diamond property and 2 more.

- **The Calculi of Lambda-Conversion** - Alonzo Church, 1941, book, Princeton University Press. Church's own account of the λ-calculus as a calculus of conversion, with the λI-calculus, in which the variable of each λ must occur in its body, as the main system.
- **Combinatory Logic, Volume I** - Haskell B. Curry and Robert Feys, 1958, book, North-Holland. The treatise on combinatory logic and the λ-calculus. It gives the definition of substitution with renaming by cases that most later books use, and it states the standardization theorem.
- **The Lambda Calculus: Its Syntax and Semantics** - Henk P. Barendregt, 1984, book, North-Holland. The reference work on the untyped λ-calculus, with conversion, reduction, confluence, strategies, standardization, combinators and models.
- [Lambda-Calculus and Combinators: An Introduction](https://doi.org/10.1017/CBO9780511809835) - J. Roger Hindley and Jonathan P. Seldin, 2008, book, Cambridge University Press. A textbook of the λ-calculus and combinatory logic at the level of this chapter, with substitution, reduction, the Church-Rosser theorem and simple types.
- [Some properties of conversion](https://doi.org/10.1090/s0002-9947-1936-1501858-0) - Alonzo Church and J. Barkley Rosser, 1936, article (free), Transactions of the American Mathematical Society. The proof that conversion in the λ-calculus is confluent, so that a term has at most one normal form.
- [Parallel reductions in λ-calculus](https://doi.org/10.1006/inco.1995.1057) - Masako Takahashi, 1995, article (free), Information and Computation. Short proofs of the Church-Rosser theorem and of the standardization theorem with parallel reduction and the complete development M* of a term.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura and Sebastian Ullrich, 2021, chapter (free), Automated Deduction, CADE 28. The design of Lean 4.
- [A set of postulates for the foundation of logic](https://doi.org/10.2307/1968337) - Alonzo Church, 1932, article, Annals of Mathematics. The paper that introduced the notation λx.M for a function given by a rule, as part of a system of logic that later proved inconsistent.
- [The inconsistency of certain formal logics](https://doi.org/10.2307/1968646) - Stephen Cole Kleene and J. Barkley Rosser, 1935, article, Annals of Mathematics. The proof that the systems of logic of Church and of Curry, built on the untyped λ-calculus and on combinators, are inconsistent.
- [An unsolvable problem of elementary number theory](https://doi.org/10.2307/2371045) - Alonzo Church, 1936, article, American Journal of Mathematics. Church's thesis, and the proof that no λ-definable function decides whether a λ-term has a normal form.
- [On computable numbers, with an application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230) - Alan M. Turing, 1937, article, Proceedings of the London Mathematical Society. Turing machines, and a second proof, independent of Church's, that validity in first-order logic is not decidable.
- [Lambda calculus notation with nameless dummies, a tool for automatic formula manipulation, with application to the Church-Rosser theorem](https://doi.org/10.1016/1385-7258(72)90034-0) - Nicolaas G. de Bruijn, 1972, article, Indagationes Mathematicae (Proceedings). The paper that replaces bound variables by numbers that count binders, written for the proof checker Automath.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 2. Simple types and Tait's normalization proof

[Read the chapter online](https://math3.tamnd.com/read/f7/simple-types/).

Key ideas: simple type, typing context, typing judgement, simply typed λ-calculus, subject reduction, unifier, principal type, reducible term.

- [Proofs and Types](https://www.paultaylor.eu/stable/Proofs+Types) - Jean-Yves Girard, Yves Lafont and others, 1989, book (free), Cambridge University Press. Short lectures on the simply typed calculus, the proof of weak normalization by degrees (Chapter 4), Tait's proof of strong normalization by reducibility (Chapter 6), System T and System F.
- **Combinatory Logic, Volume I** - Haskell B. Curry and Robert Feys, 1958, book, North-Holland. The treatise on combinatory logic and the λ-calculus. It gives the definition of substitution with renaming by cases that most later books use, and it states the standardization theorem.
- **The Lambda Calculus: Its Syntax and Semantics** - Henk P. Barendregt, 1984, book, North-Holland. The reference work on the untyped λ-calculus, with conversion, reduction, confluence, strategies, standardization, combinators and models.
- [Lambda-Calculus and Combinators: An Introduction](https://doi.org/10.1017/CBO9780511809835) - J. Roger Hindley and Jonathan P. Seldin, 2008, book, Cambridge University Press. A textbook of the λ-calculus and combinatory logic at the level of this chapter, with substitution, reduction, the Church-Rosser theorem and simple types.
- [Functionality in combinatory logic](https://doi.org/10.1073/pnas.20.11.584) - H. B. Curry, 1934, article (free), Proceedings of the National Academy of Sciences. Gives each combinator a type, and sees that the types of the basic combinators are the axioms of implicational logic. This is the first form of propositions as types.
- [A theory of type polymorphism in programming](https://doi.org/10.1016/0022-0000(78)90014-4) - Robin Milner, 1978, article (free), Journal of Computer and System Sciences. The type system of the language ML, with let-polymorphism, and the inference algorithm W built on unification; well-typed programs do not go wrong.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura and Sebastian Ullrich, 2021, chapter (free), Automated Deduction, CADE 28. The design of Lean 4.
- [A set of postulates for the foundation of logic](https://doi.org/10.2307/1968337) - Alonzo Church, 1932, article, Annals of Mathematics. The paper that introduced the notation λx.M for a function given by a rule, as part of a system of logic that later proved inconsistent.
- [The inconsistency of certain formal logics](https://doi.org/10.2307/1968646) - Stephen Cole Kleene and J. Barkley Rosser, 1935, article, Annals of Mathematics. The proof that the systems of logic of Church and of Curry, built on the untyped λ-calculus and on combinators, are inconsistent.
- [A formulation of the simple theory of types](https://doi.org/10.2307/2266170) - Alonzo Church, 1940, article, Journal of Symbolic Logic. The simple theory of types with the lambda notation for functions, the ancestor of the function types of Lean.
- [The inconsistency of certain formal logics](https://doi.org/10.2307/2269292) - H. B. Curry, 1942, article, Journal of Symbolic Logic. A short proof that a system with a fixed point combinator and the usual rules of implication proves every formula. It needs no negation, and is known as Curry's paradox.
- [A machine-oriented logic based on the resolution principle](https://doi.org/10.1145/321250.321253) - J. A. Robinson, 1965, article, Journal of the ACM. The resolution rule of automated proof, and the unification algorithm that finds a most general unifier of two terms or shows that none exists.
- [Intensional interpretations of functionals of finite type I](https://doi.org/10.2307/2271658) - W. W. Tait, 1967, article, Journal of Symbolic Logic. Introduces the method of computable (reducible) terms, defined by induction on types, and proves with it that the terms of finite type normalize.
- [The principal type-scheme of an object in combinatory logic](https://doi.org/10.2307/1995158) - R. Hindley, 1969, article, Transactions of the American Mathematical Society. Proves that every typable term of combinatory logic has a principal type scheme, of which all its types are instances, and computes it by unification.
- [Definierbare Funktionen im λ-Kalkül mit Typen](https://doi.org/10.1007/BF02276799) - Helmut Schwichtenberg, 1975, article, Archiv für mathematische Logik und Grundlagenforschung. In German. A two-page paper. States that the functions on Church numerals definable in the simply typed λ-calculus are the extended polynomials, built from constants, sums, products and a test for zero.
- **An early proof of normalization by A. M. Turing** - R. O. Gandy, 1980, chapter, To H. B. Curry: Essays on Combinatory Logic, Lambda Calculus and Formalism. The book is edited by J. P. Seldin and J. R. Hindley. Gandy publishes and explains an unpublished note of Turing that proves weak normalization of the simply typed calculus by contracting redexes of the largest degree, so that a measure built from the degrees of the redexes goes down.
- [Principal type-schemes for functional programs](https://doi.org/10.1145/582153.582176) - Luis Damas and Robin Milner, 1982, paper, Proceedings of the 9th ACM SIGPLAN-SIGACT Symposium on Principles of Programming Languages (POPL '82). Proves that the algorithm W of Milner finds a principal type scheme for each typable term of ML with let-polymorphism, and that every type of the term is an instance of it.

### 3. The Curry-Howard correspondence

[Read the chapter online](https://math3.tamnd.com/read/f7/curry-howard/).

Key ideas: BHK interpretation, Curry-Howard correspondence, detour, subformula property, disjunction property, inhabitation problem, Kripke model, negative translation.

- [Proofs and Types](https://www.paultaylor.eu/stable/Proofs+Types) - Jean-Yves Girard, Yves Lafont and others, 1989, book (free), Cambridge University Press. Short lectures on the simply typed calculus, the proof of weak normalization by degrees (Chapter 4), Tait's proof of strong normalization by reducibility (Chapter 6), System T and System F.
- **Combinatory Logic, Volume I** - Haskell B. Curry and Robert Feys, 1958, book, North-Holland. The treatise on combinatory logic and the λ-calculus. It gives the definition of substitution with renaming by cases that most later books use, and it states the standardization theorem.
- **Natural Deduction: A Proof-Theoretical Study** - Dag Prawitz, 1965, book, Almqvist & Wiksell. Reprinted by Dover in 2006, with the ISBN given here. Proves that every derivation of natural deduction can be brought to a normal form, in which no formula is introduced and then eliminated, for intuitionistic logic and for classical logic without disjunction and the existential quantifier, and derives the subformula property and the consistency of the systems from it.
- **Introduction to Higher Order Categorical Logic** - J. Lambek and P. J. Scott, 1986, book, Cambridge University Press. Part I shows that the typed λ-calculi with products are the internal languages of the cartesian closed categories, and Part II treats toposes as models of higher-order logic.
- **Lectures on the Curry-Howard Isomorphism** - Morten Heine Sørensen and Paweł Urzyczyn, 2006, book, Elsevier. A course on the correspondence of proofs and terms, with intuitionistic logic, Kripke models, normalization, the inhabitation problem and its complexity, classical logic and control operators, sequent calculus, System F and dependent types.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, book, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Functionality in combinatory logic](https://doi.org/10.1073/pnas.20.11.584) - H. B. Curry, 1934, article (free), Proceedings of the National Academy of Sciences. Gives each combinator a type, and sees that the types of the basic combinators are the axioms of implicational logic. This is the first form of propositions as types.
- [Zur Deutung der intuitionistischen Logik](https://doi.org/10.1007/BF01186549) - A. Kolmogoroff, 1932, article, Mathematische Zeitschrift. In German. Reads the formulas of intuitionistic logic as problems and a proof of a formula as a solution of its problem; a solution of A → B turns each solution of A into a solution of B.
- [Untersuchungen über das logische Schließen. I](https://doi.org/10.1007/BF01201353) - Gerhard Gentzen, 1935, article, Mathematische Zeitschrift. In German. Natural deduction (the calculi NJ and NK), with rules to introduce and to use each connective and quantifier, and the calculus of sequents (LJ and LK). Gentzen writes the universal quantifier as an upside-down A.
- [Semantical analysis of intuitionistic logic I](https://doi.org/10.1016/S0049-237X(08)71685-9) - Saul A. Kripke, 1965, chapter, Formal Systems and Recursive Functions. Models of intuitionistic logic in which a set of states of knowledge, ordered by growth, forces formulas. Proves that intuitionistic predicate logic is sound and complete for these models.
- [Intuitionistic propositional logic is polynomial-space complete](https://doi.org/10.1016/0304-3975(79)90006-9) - Richard Statman, 1979, article, Theoretical Computer Science. Proves that deciding whether a formula of intuitionistic propositional logic is derivable is PSPACE-complete, already for formulas with implication only, by a reduction from quantified Boolean formulas.
- **The formulae-as-types notion of construction** - W. A. Howard, 1980, chapter, To H. B. Curry: Essays on Combinatory Logic, Lambda Calculus and Formalism. A manuscript of 1969, printed in 1980 in the volume edited by J. P. Seldin and J. R. Hindley. It matches the proofs of natural deduction with the terms of typed lambda calculus, and reads the quantifiers as dependent types.
- [A formulae-as-types notion of control](https://doi.org/10.1145/96709.96714) - Timothy G. Griffin, 1990, paper, Proceedings of the 17th ACM SIGPLAN-SIGACT Symposium on Principles of Programming Languages (POPL '90). Shows that the control operator call/cc of Scheme can be typed with Peirce's law and the operator C of Felleisen with double negation elimination, so that classical proofs become programs with jumps.

### 4. Sequent calculus and cut elimination

[Read the chapter online](https://math3.tamnd.com/read/f7/cut-elimination/).

Key ideas: sequent, sequent calculus, cut rule, cut elimination, Craig interpolation, contraction-free sequent calculus.

- **Introduction to Metamathematics** - S. C. Kleene, 1952, book, North-Holland. The standard text of recursive function theory for decades. It treats the partial recursive functions, the T predicate and the normal form, and introduces the names Church's thesis and Turing's thesis.
- [Basic Proof Theory](https://doi.org/10.1017/CBO9781139168717) - A. S. Troelstra and H. Schwichtenberg, 2000, book, Cambridge University Press. The reference book on the systems of natural deduction, sequent calculi and Hilbert systems and their translations. It names the calculi G1, G2 and G3 with their classical, intuitionistic and minimal variants, proves cut elimination and normalization with bounds on the size, and treats G4ip and interpolation.
- [Structural Proof Theory](https://doi.org/10.1017/CBO9780511527340) - Sara Negri and Jan von Plato, 2001, book, Cambridge University Press. With an appendix by Aarne Ranta. A textbook on sequent calculi in the form G3, in which weakening and contraction are admissible and cut elimination is proved by induction on the cut formula and the heights, as in this chapter. It treats the contraction-free calculus for intuitionistic logic and the relation of sequent calculus to natural deduction.
- **Lectures on the Curry-Howard Isomorphism** - Morten Heine Sørensen and Paweł Urzyczyn, 2006, book, Elsevier. A course on the correspondence of proofs and terms, with intuitionistic logic, Kripke models, normalization, the inhabitation problem and its complexity, classical logic and control operators, sequent calculus, System F and dependent types.
- [Untersuchungen über das logische Schließen. I](https://doi.org/10.1007/BF01201353) - Gerhard Gentzen, 1935, article, Mathematische Zeitschrift. In German. Natural deduction (the calculi NJ and NK), with rules to introduce and to use each connective and quantifier, and the calculus of sequents (LJ and LK). Gentzen writes the universal quantifier as an upside-down A.
- [Untersuchungen über das logische Schließen. II](https://doi.org/10.1007/BF01201363) - Gerhard Gentzen, 1935, article, Mathematische Zeitschrift. In German. The second part of the paper. It applies the Hauptsatz to prove the consistency of predicate logic, a decision procedure for intuitionistic propositional logic and a sharpened form of the Hauptsatz, and it proves that the calculi of natural deduction, of sequents and of Hilbert style derive the same formulas.
- [Three uses of the Herbrand-Gentzen theorem in relating model theory and proof theory](https://doi.org/10.2307/2963594) - William Craig, 1957, article, Journal of Symbolic Logic. The interpolation theorem for first-order logic, proved from the theorem of Herbrand and Gentzen.
- [Contraction-free sequent calculi for intuitionistic logic](https://doi.org/10.2307/2275431) - Roy Dyckhoff, 1992, article, Journal of Symbolic Logic. The calculus G4ip (called LJT in the paper), in which the rule for an implication on the left depends on the form of its antecedent and no rule needs contraction, so that a search for proofs terminates without a loop check.
- [An O(n log n)-space decision procedure for intuitionistic propositional logic](https://doi.org/10.1093/logcom/3.1.63) - Jörg Hudelmaier, 1993, article, Journal of Logic and Computation. A contraction-free calculus for intuitionistic propositional logic, found independently of Dyckhoff, in which every branch of a derivation has a length linear in the size of the end sequent; it gives a decision procedure in O(n log n) space.

### 5. System F and parametricity

[Read the chapter online](https://math3.tamnd.com/read/f7/system-f/).

Key ideas: System F, polymorphic type, impredicative encoding, second-order propositional logic, parametricity, free theorem.

- [Proofs and Types](https://www.paultaylor.eu/stable/Proofs+Types) - Jean-Yves Girard, Yves Lafont and others, 1989, book (free), Cambridge University Press. Short lectures on the simply typed calculus, the proof of weak normalization by degrees (Chapter 4), Tait's proof of strong normalization by reducibility (Chapter 6), System T and System F.
- **Lectures on the Curry-Howard Isomorphism** - Morten Heine Sørensen and Paweł Urzyczyn, 2006, book, Elsevier. A course on the correspondence of proofs and terms, with intuitionistic logic, Kripke models, normalization, the inhabitation problem and its complexity, classical logic and control operators, sequent calculus, System F and dependent types.
- [Towards a theory of type structure](https://doi.org/10.1007/3-540-06859-7_148) - John C. Reynolds, 1974, paper, Programming Symposium, Paris, April 9-11, 1974. Introduces the polymorphic lambda calculus, found independently of Girard's System F, with type abstraction and type application, and the first statement of the representation independence that became parametricity.
- **Types, abstraction and parametric polymorphism** - John C. Reynolds, 1983, paper, Information Processing 83: Proceedings of the IFIP 9th World Computer Congress. States the abstraction theorem, that every term of the polymorphic lambda calculus preserves the relations that a type gives to its instances, and so founds parametricity.
- [Polymorphism is not set-theoretic](https://doi.org/10.1007/3-540-13346-1_7) - John C. Reynolds, 1984, paper, Semantics of Data Types. Proves that the polymorphic lambda calculus has no model in which each type is a set and each arrow type is the set of all functions, by an argument on the cardinality of an initial algebra.
- [Theorems for free!](https://doi.org/10.1145/99370.99404) - Philip Wadler, 1989, paper, Proceedings of the Fourth International Conference on Functional Programming Languages and Computer Architecture (FPCA '89). Reads a theorem off the type of each polymorphic function by Reynolds's abstraction theorem, such as the commutation of every function of type List X to List X with map.
- [Typability and type checking in System F are equivalent and undecidable](https://doi.org/10.1016/S0168-0072(98)00047-5) - J. B. Wells, 1999, article, Annals of Pure and Applied Logic. Proves that it is undecidable whether a term without type annotations has a type in System F in the style of Curry, by a reduction from semi-unification.
- **Interprétation fonctionnelle et élimination des coupures de l'arithmétique d'ordre supérieur** - Jean-Yves Girard, 1972, thesis, Université Paris VII (thèse d'État). The thesis that introduces System F, the polymorphic lambda calculus, and shows that a type theory with a type of all types is inconsistent (Girard's paradox).

### 6. Strong normalization of System F

[Read the chapter online](https://math3.tamnd.com/read/f7/girard-normalization/).

Key ideas: reducibility candidate, neutral term, Girard's normalization theorem.

- [Proofs and Types](https://www.paultaylor.eu/stable/Proofs+Types) - Jean-Yves Girard, Yves Lafont and others, 1989, book (free), Cambridge University Press. Short lectures on the simply typed calculus, the proof of weak normalization by degrees (Chapter 4), Tait's proof of strong normalization by reducibility (Chapter 6), System T and System F.
- [Recursion and double recursion](https://doi.org/10.1090/S0002-9904-1948-09121-2) - Raphael M. Robinson, 1948, article (free), Bulletin of the American Mathematical Society. Simplifies the function of Péter to the form A(0, n) = n + 1, A(m + 1, 0) = A(m, 1), A(m + 1, n + 1) = A(m, A(m + 1, n)), which is the one most books now use.
- [Zum Hilbertschen Aufbau der reellen Zahlen](https://doi.org/10.1007/BF01459088) - Wilhelm Ackermann, 1928, article, Mathematische Annalen. In German. Defines a function of three natural numbers by nested recursion, whose first cases are addition, multiplication and powers, and proves that it is not primitive recursive.
- [Konstruktion nichtrekursiver Funktionen](https://doi.org/10.1007/BF01472200) - Rózsa Péter, 1935, article, Mathematische Annalen. In German. Builds functions of two arguments by nested recursion that are computable but not primitive recursive, by a diagonal argument and by bounds on growth; the function of two arguments now called the Ackermann-Péter function descends from this paper.
- [Intensional interpretations of functionals of finite type I](https://doi.org/10.2307/2271658) - W. W. Tait, 1967, article, Journal of Symbolic Logic. Introduces the method of computable (reducible) terms, defined by induction on types, and proves with it that the terms of finite type normalize.
- [Une extension de l'interprétation de Gödel à l'analyse, et son application à l'élimination des coupures dans l'analyse et la théorie des types](https://doi.org/10.1016/S0049-237X(08)70843-7) - Jean-Yves Girard, 1971, paper, Proceedings of the Second Scandinavian Logic Symposium. In French. Introduces System F and proves its normalization with the reducibility candidates, which quantify over sets of terms.
- **On Girard's "candidats de reductibilité** - Jean H. Gallier, 1990, paper, Logic and Computer Science. A survey of the reducibility candidates and their variants, with proofs of strong normalization and of the Church-Rosser property for typed λ-calculi, System F among them.
- **Interprétation fonctionnelle et élimination des coupures de l'arithmétique d'ordre supérieur** - Jean-Yves Girard, 1972, thesis, Université Paris VII (thèse d'État). The thesis that introduces System F, the polymorphic lambda calculus, and shows that a type theory with a type of all types is inconsistent (Girard's paradox).

### 7. Dependent types: Π, Σ and the λ-cube

[Read the chapter online](https://math3.tamnd.com/read/f7/dependent-types/).

Key ideas: Π-type, Σ-type, pure type system, λ-cube, calculus of constructions, conversion rule, bidirectional type checking, normalization by evaluation.

- **Intuitionistic Type Theory** - Per Martin-Löf, 1984, book, Bibliopolis. Notes by Giovanni Sambin of lectures given in Padua in June 1980. The type theory with dependent function types, dependent pairs and identity types, in which a proposition is the type of its proofs.
- **Computation and Reasoning: A Type Theory for Computer Science** - Zhaohui Luo, 1994, book, Clarendon Press, Oxford University Press. The extended calculus of constructions, which adds strong Σ-types and a cumulative tower of predicative universes to the calculus of constructions, with a proof of strong normalization.
- [Type Theory and Formal Proof: An Introduction](https://doi.org/10.1017/CBO9781139567725) - Rob Nederpelt and Herman Geuvers, 2014, book, Cambridge University Press. A textbook that climbs the λ-cube one corner at a time, from the simply typed calculus through λ2, λω and λP to the calculus of constructions, and then adds definitions and formal proofs.
- [The mathematical language AUTOMATH, its usage, and some of its extensions](https://doi.org/10.1007/BFb0060623) - N. G. de Bruijn, 1970, chapter, Symposium on Automatic Demonstration. The first description in print of Automath, the language for mathematics that de Bruijn started in Eindhoven in 1967, in which a computer checks each line of a proof.
- [An intuitionistic theory of types: predicative part](https://doi.org/10.1016/S0049-237X(08)71945-1) - Per Martin-Löf, 1975, chapter, Logic Colloquium '73. The predicative type theory that Martin-Löf gave after Girard's paradox, with a sequence of universes in place of a type of all types.
- [The calculus of constructions](https://doi.org/10.1016/0890-5401(88)90005-3) - Thierry Coquand and Gérard Huet, 1988, article, Information and Computation. The calculus of constructions, a dependent type theory with an impredicative type of propositions. Its extension with inductive types is the logic of Coq and, with changes, of Lean.
- [Introduction to generalized type systems](https://doi.org/10.1017/S0956796800020025) - Henk Barendregt, 1991, article, Journal of Functional Programming. Introduces the λ-cube, the eight systems between the simply typed λ-calculus and the calculus of constructions, and presents them as generalized type systems given by sorts, axioms and rules.
- [An inverse of the evaluation functional for typed λ-calculus](https://doi.org/10.1109/LICS.1991.151645) - Ulrich Berger and Helmut Schwichtenberg, 1991, paper, Proceedings of the Sixth Annual IEEE Symposium on Logic in Computer Science. Normalizes simply typed terms by evaluating them in a model of functions and reading the values back into terms, the method now called normalization by evaluation.
- **Lambda calculi with types** - Henk Barendregt, 1992, chapter, Handbook of Logic in Computer Science, Volume 2: Background: Computational Structures. A long survey of typed λ-calculi. Section 5 treats the λ-cube and pure type systems, with the generation lemma, subject reduction, the uniqueness of types and strong normalization for the systems of the cube.
- [An algorithm for type-checking dependent types](https://doi.org/10.1016/0167-6423(95)00021-6) - Thierry Coquand, 1996, article, Science of Computer Programming. A type checker for a dependent type theory that evaluates types into values with closures and compares them by reading them back, the plan of the checker of this chapter.
- [Local type inference](https://doi.org/10.1145/345099.345100) - Benjamin C. Pierce and David N. Turner, 2000, article, ACM Transactions on Programming Languages and Systems. Type inference for a language with subtyping and polymorphism by two modes, one that checks a term against a type and one that synthesizes its type, which made bidirectional checking widely known.
- [Bidirectional typing](https://doi.org/10.1145/3450952) - Jana Dunfield and Neel Krishnaswami, 2021, article, ACM Computing Surveys. A survey of bidirectional type checking, with the modes of checking and inference, where to put annotations, and the soundness and completeness of the bidirectional rules.
- **Interprétation fonctionnelle et élimination des coupures de l'arithmétique d'ordre supérieur** - Jean-Yves Girard, 1972, thesis, Université Paris VII (thèse d'État). The thesis that introduces System F, the polymorphic lambda calculus, and shows that a type theory with a type of all types is inconsistent (Girard's paradox).

### 8. Inductive types and recursors

[Read the chapter online](https://math3.tamnd.com/read/f7/inductive-types/).

Key ideas: System T, eliminator, ι-reduction, strictly positive, W-type, inductive family.

- [Proofs and Types](https://www.paultaylor.eu/stable/Proofs+Types) - Jean-Yves Girard, Yves Lafont and others, 1989, book (free), Cambridge University Press. Short lectures on the simply typed calculus, the proof of weak normalization by degrees (Chapter 4), Tait's proof of strong normalization by reducibility (Chapter 6), System T and System F.
- **Intuitionistic Type Theory** - Per Martin-Löf, 1984, book, Bibliopolis. Notes by Giovanni Sambin of lectures given in Padua in June 1980. The type theory with dependent function types, dependent pairs and identity types, in which a proposition is the type of its proofs.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura and Sebastian Ullrich, 2021, chapter (free), Automated Deduction, CADE 28. The design of Lean 4.
- [Über eine bisher noch nicht benützte Erweiterung des finiten Standpunktes](https://doi.org/10.1111/j.1746-8361.1958.tb01464.x) - Kurt Gödel, 1958, article, Dialectica. The Dialectica interpretation. It reads each formula of intuitionistic arithmetic as a statement about the primitive recursive functionals of finite type, the terms of what is now called System T, and so reduces the consistency of arithmetic to the computation of these terms.
- [Intensional interpretations of functionals of finite type I](https://doi.org/10.2307/2271658) - W. W. Tait, 1967, article, Journal of Symbolic Logic. Introduces the method of computable (reducible) terms, defined by induction on types, and proves with it that the terms of finite type normalize.
- [Inductively defined types](https://doi.org/10.1007/3-540-52335-9_47) - Thierry Coquand and Christine Paulin, 1990, chapter, COLOG-88. Adds inductive types, each with its constructors and its recursor, to the calculus of constructions.
- [Inductive types and type constraints in the second-order lambda calculus](https://doi.org/10.1016/0168-0072(91)90069-X) - Nax Paul Mendler, 1991, article, Annals of Pure and Applied Logic. Adds inductive types to the second-order lambda calculus, with a new form of recursion, and gives conditions on the types under which the terms stay strongly normalizing.
- [Inductive definitions in the system Coq: rules and properties](https://doi.org/10.1007/BFb0037116) - Christine Paulin-Mohring, 1993, chapter, Typed Lambda Calculi and Applications, TLCA '93. The rules for inductive definitions in Coq, with parameters and indices, the condition of strict positivity, and the elimination rules for the sorts of propositions and of sets.
- [Inductive families](https://doi.org/10.1007/BF01211308) - Peter Dybjer, 1994, article, Formal Aspects of Computing. A general scheme for the inductive families of Martin-Löf's type theory, with the formation, introduction, elimination and equality rules read off from the constructors.

### 9. The calculus of inductive constructions

[Read the chapter online](https://math3.tamnd.com/read/f7/inductive-constructions/).

Key ideas: calculus of inductive constructions, global environment, mutual inductive types, nested inductive type, guard condition.

- [Failure of normalization in impredicative type theory with proof-irrelevant propositional equality](https://arxiv.org/abs/1911.08174) - Andreas Abel and Thierry Coquand, 2020, article (free), Logical Methods in Computer Science. [doi](https://doi.org/10.23638/LMCS-16(2:14)2020). Gives a typed term with no normal form in a type theory with an impredicative sort of propositions and a proof-irrelevant equality, as in Lean, by adapting Girard's counterexample for System F with a decider for type equality. It refutes a conjecture of Werner.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura and Sebastian Ullrich, 2021, chapter (free), Automated Deduction, CADE 28. The design of Lean 4.
- [The calculus of constructions](https://doi.org/10.1016/0890-5401(88)90005-3) - Thierry Coquand and Gérard Huet, 1988, article, Information and Computation. The calculus of constructions, a dependent type theory with an impredicative type of propositions. Its extension with inductive types is the logic of Coq and, with changes, of Lean.
- [Inductively defined types](https://doi.org/10.1007/3-540-52335-9_47) - Thierry Coquand and Christine Paulin, 1990, chapter, COLOG-88. Adds inductive types, each with its constructors and its recursor, to the calculus of constructions.
- [Inductive definitions in the system Coq: rules and properties](https://doi.org/10.1007/BFb0037116) - Christine Paulin-Mohring, 1993, chapter, Typed Lambda Calculi and Applications, TLCA '93. The rules for inductive definitions in Coq, with parameters and indices, the condition of strict positivity, and the elimination rules for the sorts of propositions and of sets.
- [Codifying guarded definitions with recursive schemes](https://doi.org/10.1007/3-540-60579-7_3) - Eduardo Giménez, 1995, paper, Types for Proofs and Programs, TYPES 1994. Defines the guard condition on fixpoints over inductive types in Coq, and translates each guarded definition into one by recursors.
- [Une théorie des constructions inductives](https://theses.hal.science/tel-00196524) - Benjamin Werner, 1994, thesis (free), Université Paris VII (thèse de doctorat). Proves strong normalization of the calculus of constructions with inductive types, recursors that eliminate into types (strong elimination) and η-conversion, and proves confluence of the typed terms from it.
- [The type theory of Lean](https://github.com/digama0/lean-type-theory/releases/tag/v1.0) - Mario Carneiro, 2019, thesis (free), Carnegie Mellon University (master's thesis). Sets out the rules of the kernel of Lean 3, with universe levels built from max and imax, the impredicative and proof irrelevant universe of propositions and subsingleton elimination, and builds a set model from inaccessible cardinals. It shows that definitional equality is undecidable and that the algorithmic check of definitional equality is not transitive, with examples built from the type Acc.

### 10. Universes, impredicativity and proof irrelevance

[Read the chapter online](https://math3.tamnd.com/read/f7/universes/).

Key ideas: cumulative universe, level expression, universe polymorphism, impredicative universe, large elimination, Girard's paradox, subsingleton elimination, definitional proof irrelevance.

- [Mathematical logic as based on the theory of types](https://doi.org/10.2307/2369948) - Bertrand Russell, 1908, article, American Journal of Mathematics. The theory of types, made to avoid the paradox of the set of all sets that are not members of themselves.
- **An analysis of Girard's paradox** - Thierry Coquand, 1986, paper, Proceedings of the First Annual IEEE Symposium on Logic in Computer Science (LICS 1986). Shows that the paradox of Girard also holds in weaker systems, among them the calculus of constructions with one more impredicative universe above the universe of propositions.
- [Type checking with universes](https://doi.org/10.1016/0304-3975(90)90108-T) - Robert Harper and Robert Pollack, 1991, article, Theoretical Computer Science. Gives an algorithm that checks terms of the calculus of constructions with a cumulative hierarchy of universes, where the levels are left as variables and the checker solves the constraints between them.
- [A simplification of Girard's paradox](https://doi.org/10.1007/BFb0014058) - Antonius J. C. Hurkens, 1995, chapter, Typed Lambda Calculi and Applications, TLCA 1995. A short term of type False in a type theory with a type of all types, which makes Girard's paradox of 1972 small enough to check by hand.
- [The type theory of Lean](https://github.com/digama0/lean-type-theory/releases/tag/v1.0) - Mario Carneiro, 2019, thesis (free), Carnegie Mellon University (master's thesis). Sets out the rules of the kernel of Lean 3, with universe levels built from max and imax, the impredicative and proof irrelevant universe of propositions and subsingleton elimination, and builds a set model from inaccessible cardinals. It shows that definitional equality is undecidable and that the algorithmic check of definitional equality is not transitive, with examples built from the type Acc.
- **A theory of types** - Per Martin-Löf, 1971, report, Department of Mathematics, University of Stockholm (preprint 71-3). The first form of the intuitionistic theory of types, with a universe V that contains itself, V in V. Girard showed that this system is inconsistent.
- **Interprétation fonctionnelle et élimination des coupures de l'arithmétique d'ordre supérieur** - Jean-Yves Girard, 1972, thesis, Université Paris VII (thèse d'État). The thesis that introduces System F, the polymorphic lambda calculus, and shows that a type theory with a type of all types is inconsistent (Girard's paradox).

### 11. The identity type and a glimpse of univalence

[Read the chapter online](https://math3.tamnd.com/read/f7/identity-types/).

Key ideas: identity type, path induction, transport along a path, uniqueness of identity proofs, axiom K, groupoid model, contractible type, bi-invertible map and 2 more.

- [Homotopy Type Theory: Univalent Foundations of Mathematics](https://homotopytypetheory.org/book/) - The Univalent Foundations Program, 2013, book (free), Institute for Advanced Study. Free under CC BY-SA, also as arXiv:1308.0729. Chapter 2 treats types as spaces, paths, transport, equivalences, function extensionality and univalence. Section 4.9 proves function extensionality from univalence, and Chapter 9 treats univalent categories.
- **Intuitionistic Type Theory** - Per Martin-Löf, 1984, book, Bibliopolis. Notes by Giovanni Sambin of lectures given in Padua in June 1980. The type theory with dependent function types, dependent pairs and identity types, in which a proposition is the type of its proofs.
- [Extensional Constructs in Intensional Type Theory](https://doi.org/10.1007/978-1-4471-0963-1) - Martin Hofmann, 1997, book, Springer. The PhD thesis of Hofmann, Edinburgh 1995. It studies function extensionality, quotient types and uniqueness of identity proofs in intensional type theory, gives models in which function extensionality fails, and shows how the extensional theory reduces to the intensional one with these principles added.
- [Homotopy theoretic models of identity types](https://arxiv.org/abs/0709.0248) - Steve Awodey and Michael A. Warren, 2009, article (free), Mathematical Proceedings of the Cambridge Philosophical Society. [doi](https://doi.org/10.1017/S0305004108001783). Interprets identity types in a model category with a weak factorization system, with the identity type of A read as the path object of A. The type theory of Martin-Löf so has models in spaces and in simplicial sets.
- [Weak omega-categories from intensional type theory](https://arxiv.org/abs/0812.0409) - Peter LeFanu Lumsdaine, 2010, article (free), Logical Methods in Computer Science. [doi](https://doi.org/10.2168/LMCS-6(3:24)2010). Shows that the terms of each type of intensional Martin-Löf type theory, with the identity types at each level, form a weak ω-category in the sense of Batanin and Leinster, in fact a weak ω-groupoid.
- [Types are weak ω-groupoids](https://arxiv.org/abs/0812.0298) - Benno van den Berg and Richard Garner, 2011, article (free), Proceedings of the London Mathematical Society. [doi](https://doi.org/10.1112/plms/pdq026). Proves that each type of intensional Martin-Löf type theory, with its iterated identity types, carries the structure of a weak ω-groupoid, independently of Lumsdaine.
- [Univalent categories and the Rezk completion](https://arxiv.org/abs/1303.0584) - Benedikt Ahrens, Krzysztof Kapulkin and others, 2015, article (free), Mathematical Structures in Computer Science. [doi](https://doi.org/10.1017/S0960129514000486). Defines categories in univalent foundations and calls a category univalent when its isomorphisms are its identities. Between univalent categories the type of equivalences is equivalent to the type of identities, so equivalent univalent categories are equal.
- [Cubical type theory: a constructive interpretation of the univalence axiom](https://arxiv.org/abs/1611.02108) - Cyril Cohen, Thierry Coquand and others, 2018, article (free), 21st International Conference on Types for Proofs and Programs (TYPES 2015), LIPIcs. [doi](https://doi.org/10.4230/LIPIcs.TYPES.2015.5). A type theory in which a path is a map from an abstract interval, with a model in cubical sets. Univalence and function extensionality are theorems of the theory, and transport computes.
- [The simplicial model of univalent foundations (after Voevodsky)](https://arxiv.org/abs/1211.2851) - Krzysztof Kapulkin and Peter LeFanu Lumsdaine, 2021, article (free), Journal of the European Mathematical Society. [doi](https://doi.org/10.4171/JEMS/1050). Writes out the model of Voevodsky in Kan simplicial sets. It interprets Martin-Löf type theory with Π-types, Σ-types, identity types and a univalent universe, so the univalence axiom is consistent with the rules, relative to ZFC with inaccessible cardinals.
- [An intuitionistic theory of types: predicative part](https://doi.org/10.1016/S0049-237X(08)71945-1) - Per Martin-Löf, 1975, chapter, Logic Colloquium '73. The predicative type theory that Martin-Löf gave after Girard's paradox, with a sequence of universes in place of a type of all types.
- [A coherence theorem for Martin-Löf's type theory](https://doi.org/10.1017/S0956796898003153) - Michael Hedberg, 1998, article, Journal of Functional Programming. Proves that a type with decidable equality satisfies uniqueness of identity proofs, by the rules of intensional Martin-Löf type theory with no added axiom.
- [The groupoid interpretation of type theory](https://doi.org/10.1093/oso/9780198501275.003.0008) - Martin Hofmann and Thomas Streicher, 1998, chapter, Twenty-Five Years of Constructive Type Theory. Interprets each type of intensional Martin-Löf type theory as a groupoid, and the identity type at two points as the set of arrows between them. The model has a type with two different loops at a point, so uniqueness of identity proofs is not provable from the rules. Proceedings of a meeting in Venice in 1995.

### 12. The kernel of Lean and its three axioms

[Read the chapter online](https://math3.tamnd.com/read/f7/lean-kernel/).

Key ideas: kernel expression, δ-reduction, ζ-reduction, η for structures, Diaconescu's theorem, axioms of a declaration, independent checker.

- [Axiom of choice and complementation](https://doi.org/10.1090/S0002-9939-1975-0373893-X) - Radu Diaconescu, 1975, article (free), Proceedings of the American Mathematical Society. Shows that a topos in which the axiom of choice holds is Boolean. Read in logic, the axiom of choice gives the law of the excluded middle.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura and Sebastian Ullrich, 2021, chapter (free), Automated Deduction, CADE 28. The design of Lean 4.
- [The mathematical language AUTOMATH, its usage, and some of its extensions](https://doi.org/10.1007/BFb0060623) - N. G. de Bruijn, 1970, chapter, Symposium on Automatic Demonstration. The first description in print of Automath, the language for mathematics that de Bruijn started in Eindhoven in 1967, in which a computer checks each line of a proof.
- [Choice implies excluded middle](https://doi.org/10.1002/malq.19780242514) - N. D. Goodman and J. Myhill, 1978, article, Zeitschrift für mathematische Logik und Grundlagen der Mathematik. A one page proof, found apart from Diaconescu, that the axiom of choice in constructive set theory gives the excluded middle.
- [The Lean theorem prover (system description)](https://doi.org/10.1007/978-3-319-21401-6_26) - Leonardo de Moura, Soonho Kong and others, 2015, chapter, Automated Deduction, CADE-25. The first description of Lean, with its small kernel for the calculus of inductive constructions, its universe levels and its separation of the elaborator from the kernel.
- [The type theory of Lean](https://github.com/digama0/lean-type-theory/releases/tag/v1.0) - Mario Carneiro, 2019, thesis (free), Carnegie Mellon University (master's thesis). Sets out the rules of the kernel of Lean 3, with universe levels built from max and imax, the impredicative and proof irrelevant universe of propositions and subsingleton elimination, and builds a set model from inaccessible cardinals. It shows that definitional equality is undecidable and that the algorithmic check of definitional equality is not transitive, with examples built from the type Acc.
- [Lean4Lean: Verifying a typechecker for Lean, in Lean](https://arxiv.org/abs/2403.14064) - Mario Carneiro, 2024, preprint (free). An external checker for Lean 4 written in Lean, which checks all of Mathlib, with work towards a formal proof of the type theory of Lean and of parts of the checker. The abstract reports that one soundness bug was found and fixed as a result of this work.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura and others, 2024, web page (free), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.
- [The Lean Language Reference](https://lean-lang.org/doc/reference/latest/) - Lean FRO, 2026, web page (free), Lean FRO. The reference manual of Lean 4, with sections on the kernel, the axioms, definitions, external kernels and the validation of proofs.

### 13. Consistency and the strength of type theories

[Read the chapter online](https://math3.tamnd.com/read/f7/strength/).

Key ideas: relative consistency, consistency strength, canonicity, set model.

- [Proofs and Types](https://www.paultaylor.eu/stable/Proofs+Types) - Jean-Yves Girard, Yves Lafont and others, 1989, book (free), Cambridge University Press. Short lectures on the simply typed calculus, the proof of weak normalization by degrees (Chapter 4), Tait's proof of strong normalization by reducibility (Chapter 6), System T and System F.
- **Intuitionistic Type Theory** - Per Martin-Löf, 1984, book, Bibliopolis. Notes by Giovanni Sambin of lectures given in Padua in June 1980. The type theory with dependent function types, dependent pairs and identity types, in which a proposition is the type of its proofs.
- **Lectures on the Curry-Howard Isomorphism** - Morten Heine Sørensen and Paweł Urzyczyn, 2006, book, Elsevier. A course on the correspondence of proofs and terms, with intuitionistic logic, Kripke models, normalization, the inhabitation problem and its complexity, classical logic and control operators, sequent calculus, System F and dependent types.
- **Set Theory** - Kenneth Kunen, 2011, book, College Publications. A graduate text on the axioms, ordinals, cardinals, the cumulative hierarchy, and the methods of independence proofs.
- [Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I](https://doi.org/10.1007/BF01700692) - Kurt Gödel, 1931, article, Monatshefte für Mathematik und Physik. In German. The paper of the incompleteness theorems. It codes formulas and proofs by numbers, defines the relation "x is a proof of y" in a list of definitions by recursion, and builds a sentence that says of itself that it is not provable.
- [The type theoretic interpretation of constructive set theory](https://doi.org/10.1016/S0049-237X(08)71989-X) - Peter Aczel, 1978, paper, Logic Colloquium '77. Interprets the constructive set theory CZF in Martin-Löf type theory with a universe and W-types, with a set as a well-founded tree whose branches are indexed by a small type, and equality of sets defined by recursion on the two trees.
- [The independence of Peano's fourth axiom from Martin-Löf's type theory without universes](https://doi.org/10.2307/2274575) - Jan M. Smith, 1988, article, Journal of Symbolic Logic. Shows that Martin-Löf type theory with no universe does not prove Peano's fourth axiom, that 0 is not a successor.
- [The strength of some Martin-Löf type theories](https://doi.org/10.1007/BF01278464) - Edward Griffor and Michael Rathjen, 1994, article, Archive for Mathematical Logic. Measures the proof-theoretic strength of Martin-Löf type theories with universes and W-types. The theory with one universe and W-types proves the consistency of the subsystem of second-order arithmetic with Δ¹₂ comprehension and bar induction.
- [Sets in types, types in sets](https://doi.org/10.1007/BFb0014566) - Benjamin Werner, 1997, paper, Theoretical Aspects of Computer Software, Third International Symposium, TACS'97, Sendai, Japan. Builds a set model of the calculus of inductive constructions with universes read as stages of the cumulative hierarchy at inaccessible cardinals, and encodes ZFC in the calculus with sets as well-founded trees, checked in Coq. The two hierarchies, with n universes and with n inaccessibles, interleave.
- [The type theory of Lean](https://github.com/digama0/lean-type-theory/releases/tag/v1.0) - Mario Carneiro, 2019, thesis (free), Carnegie Mellon University (master's thesis). Sets out the rules of the kernel of Lean 3, with universe levels built from max and imax, the impredicative and proof irrelevant universe of propositions and subsingleton elimination, and builds a set model from inaccessible cardinals. It shows that definitional equality is undecidable and that the algorithmic check of definitional equality is not transitive, with examples built from the type Acc.

## People

The people whose works this volume cites most, and the people chosen for it.

- **Thierry Coquand** - Volumes: [F4](../volumes/F4-formal-mathematics.md), [F7](../volumes/F7-type-theory.md). Cited works: 6.
- **Alonzo Church** - Volumes: [F2](../volumes/F2-logic.md), [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Cited works: 6.
- **Haskell B. Curry** - Volumes: [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Cited works: 4.
- **Helmut Schwichtenberg** - Volumes: [F7](../volumes/F7-type-theory.md). Cited works: 3.
- **Henk Barendregt** - Volumes: [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Cited works: 4.
- **Jean-Yves Girard** - Volumes: [F4](../volumes/F4-formal-mathematics.md), [F7](../volumes/F7-type-theory.md). Cited works: 3.
- **John C. Reynolds** - Volumes: [F7](../volumes/F7-type-theory.md). Cited works: 3.
- **Per Martin-Löf** - Volumes: [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Cited works: 4.
- **Benjamin Werner** - Volumes: [F7](../volumes/F7-type-theory.md), [F9](../volumes/F9-forcing.md). Cited works: 2.
- **Gerhard Gentzen** - Volumes: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F7](../volumes/F7-type-theory.md). Cited works: 3.
- **J. Barkley Rosser** - Volumes: [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Cited works: 3.
- **Krzysztof Kapulkin** - Volumes: [F7](../volumes/F7-type-theory.md). Cited works: 2.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [The Lean Language Reference](https://lean-lang.org/doc/reference/latest/) - Lean FRO, 2026, web page (free), Lean FRO. The reference manual of Lean 4, with sections on the kernel, the axioms, definitions, external kernels and the validation of proofs.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura and others, 2024, web page (free), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.
- [Lean4Lean: Verifying a typechecker for Lean, in Lean](https://arxiv.org/abs/2403.14064) - Mario Carneiro, 2024, preprint (free). An external checker for Lean 4 written in Lean, which checks all of Mathlib, with work towards a formal proof of the type theory of Lean and of parts of the checker. The abstract reports that one soundness bug was found and fixed as a result of this work.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura and Sebastian Ullrich, 2021, chapter (free), Automated Deduction, CADE 28. The design of Lean 4.
- [Bidirectional typing](https://doi.org/10.1145/3450952) - Jana Dunfield and Neel Krishnaswami, 2021, article, ACM Computing Surveys. A survey of bidirectional type checking, with the modes of checking and inference, where to put annotations, and the soundness and completeness of the bidirectional rules.
- [The simplicial model of univalent foundations (after Voevodsky)](https://arxiv.org/abs/1211.2851) - Krzysztof Kapulkin and Peter LeFanu Lumsdaine, 2021, article (free), Journal of the European Mathematical Society. [doi](https://doi.org/10.4171/JEMS/1050). Writes out the model of Voevodsky in Kan simplicial sets. It interprets Martin-Löf type theory with Π-types, Σ-types, identity types and a univalent universe, so the univalence axiom is consistent with the rules, relative to ZFC with inaccessible cardinals.
- [Failure of normalization in impredicative type theory with proof-irrelevant propositional equality](https://arxiv.org/abs/1911.08174) - Andreas Abel and Thierry Coquand, 2020, article (free), Logical Methods in Computer Science. [doi](https://doi.org/10.23638/LMCS-16(2:14)2020). Gives a typed term with no normal form in a type theory with an impredicative sort of propositions and a proof-irrelevant equality, as in Lean, by adapting Girard's counterexample for System F with a decider for type equality. It refutes a conjecture of Werner.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

Little support: Mathlib has no lambda calculus. The calculi of the volume are new work in math3-lean, as inductive types with their reduction relations; chapter 11 uses Lean itself (`propext`, `Quot.sound`, `Classical.choice`, `#print axioms`).

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
