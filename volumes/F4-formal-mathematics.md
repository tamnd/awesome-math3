# F4 Formal Mathematics

This page in Vietnamese: [Tiếng Việt](../vi/volumes/F4-formal-mathematics.md).

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F4

Undergraduate, year 2. Status: released. Size: 367 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/f4/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/F4-formal-mathematics.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/F4-formal-mathematics.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/F4-formal-mathematics-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/F4-formal-mathematics-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [F1 Proofs](../volumes/F1-proofs.md), [A1 Linear Algebra](../volumes/A1-linear-algebra.md).

Read next: [F7 Type Theory](../volumes/F7-type-theory.md).

## Why read it

Every theorem of Math 3.0 has a Lean twin, and this volume makes you able to read, change and write them. You learn to state mathematics so that a machine checks it, to find what Mathlib already knows, and to take part in a formal project.

**Milestone.** A chapter of A1 formalized end to end by the reader, from the definitions to the rank-nullity theorem, in the style of math3-lean.

## Start here

The books that most chapters of this volume cite.

- **Intuitionistic Type Theory** - Per Martin-Löf, 1984, book, Bibliopolis. Notes by Giovanni Sambin of lectures given in Padua in June 1980. The type theory with dependent function types, dependent pairs and identity types, in which a proposition is the type of its proofs.
- [Linear Algebra Done Right](https://linear.axler.net/) - Sheldon Axler, 2024, book (free), Springer. [doi](https://doi.org/10.1007/978-3-031-41026-0). Free PDF from the author's site under CC BY-NC.
- [Edinburgh LCF: A Mechanised Logic of Computation](https://doi.org/10.1007/3-540-09724-4) - Michael J. Gordon, Robin Milner and others, 1979, book, Springer. The system LCF and its language ML. Theorems form an abstract type that only the rules of inference can make, and tactics and tacticals build proofs backwards from a goal.
- **Foundations of Constructive Analysis** - Errett Bishop, 1967, book, McGraw-Hill. Analysis without the law of the excluded middle. It defines a set by the rule that constructs its members together with the relation of equality between them, the idea behind setoids in type theory.
- [Finite-Dimensional Vector Spaces](https://doi.org/10.1007/978-1-4612-6387-6) - Paul R. Halmos, 1958, book, Van Nostrand. The book that made the abstract finite-dimensional vector space the standard course; Sections 5 to 8 treat independence, bases and dimension. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics.

## Chapters

### 1. Lean 4, the editor and the infoview

[Read the chapter online](https://math3.tamnd.com/read/f4/lean-and-the-editor/).

Key ideas: proof assistant, infoview, goal, sorry placeholder.

- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, article (free), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura and Sebastian Ullrich, 2021, chapter (free), Automated Deduction, CADE 28. The design of Lean 4.
- [The mathematical language AUTOMATH, its usage, and some of its extensions](https://doi.org/10.1007/BFb0060623) - N. G. de Bruijn, 1970, chapter, Symposium on Automatic Demonstration. The first description in print of Automath, the language for mathematics that de Bruijn started in Eindhoven in 1967, in which a computer checks each line of a proof.
- **Checking Landau's "Grundlagen" in the AUTOMATH system** - L. S. van Benthem Jutting, 1977, thesis, Technische Hogeschool Eindhoven. The doctoral thesis that put all of Landau's book on the number systems, from the natural numbers to the complex numbers, into Automath and had it checked by the computer. Parts of it are reprinted in the collection Selected Papers on Automath (North-Holland, 1994).
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) - Jeremy Avigad and Patrick Massot, 2020, web page (free), leanprover-community. A tutorial on proofs in Lean with Mathlib, from calculations and logic to sets, functions, structures, linear algebra and analysis. First written for Lean 3 in 2020 and moved to Lean 4 since; it comes with a project to download and work in.
- [Natural Number Game](https://adam.math.hhu.de/#/g/leanprover-community/nng4) - Kevin Buzzard and Mohammad Pedramfar, 2023, web page (free), Lean Game Server, Heinrich Heine University Düsseldorf. A game in the browser that builds the natural numbers in Lean 4 from zero and successor, and proves the rules of addition, multiplication and order with a few tactics.
- [The Mechanics of Proof](https://hrmacbeth.github.io/math2001/) - Heather Macbeth, 2023, lecture notes (free). A first course in proofs with each proof written in Lean 4 and Mathlib, next to the proof in words.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura and others, 2024, web page (free), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.
- [Lean community website](https://leanprover-community.github.io/) - The Lean community, 2026, web page (free), leanprover-community. The pages on how to install Lean and Mathlib, how to meet the community on the Zulip chat (with the channel "new members"), and how to make a minimal working example (mwe.html).
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 2. Terms, types and propositions

[Read the chapter online](https://math3.tamnd.com/read/f4/terms-and-types/).

Key ideas: typed term, function type, lambda abstraction, dependent function type, dependent type theory, universe, type of propositions, propositions as types and 6 more.

- **Intuitionistic Type Theory** - Per Martin-Löf, 1984, book, Bibliopolis. Notes by Giovanni Sambin of lectures given in Padua in June 1980. The type theory with dependent function types, dependent pairs and identity types, in which a proposition is the type of its proofs.
- [Functionality in combinatory logic](https://doi.org/10.1073/pnas.20.11.584) - H. B. Curry, 1934, article (free), Proceedings of the National Academy of Sciences. Gives each combinator a type, and sees that the types of the basic combinators are the axioms of implicational logic. This is the first form of propositions as types.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura and Sebastian Ullrich, 2021, chapter (free), Automated Deduction, CADE 28. The design of Lean 4.
- [Mathematical logic as based on the theory of types](https://doi.org/10.2307/2369948) - Bertrand Russell, 1908, article, American Journal of Mathematics. The theory of types, made to avoid the paradox of the set of all sets that are not members of themselves.
- [A formulation of the simple theory of types](https://doi.org/10.2307/2266170) - Alonzo Church, 1940, article, Journal of Symbolic Logic. The simple theory of types with the lambda notation for functions, the ancestor of the function types of Lean.
- [The mathematical language AUTOMATH, its usage, and some of its extensions](https://doi.org/10.1007/BFb0060623) - N. G. de Bruijn, 1970, chapter, Symposium on Automatic Demonstration. The first description in print of Automath, the language for mathematics that de Bruijn started in Eindhoven in 1967, in which a computer checks each line of a proof.
- [An intuitionistic theory of types: predicative part](https://doi.org/10.1016/S0049-237X(08)71945-1) - Per Martin-Löf, 1975, chapter, Logic Colloquium '73. The predicative type theory that Martin-Löf gave after Girard's paradox, with a sequence of universes in place of a type of all types.
- **The formulae-as-types notion of construction** - W. A. Howard, 1980, chapter, To H. B. Curry: Essays on Combinatory Logic, Lambda Calculus and Formalism. A manuscript of 1969, printed in 1980 in the volume edited by J. P. Seldin and J. R. Hindley. It matches the proofs of natural deduction with the terms of typed lambda calculus, and reads the quantifiers as dependent types.
- [The calculus of constructions](https://doi.org/10.1016/0890-5401(88)90005-3) - Thierry Coquand and Gérard Huet, 1988, article, Information and Computation. The calculus of constructions, a dependent type theory with an impredicative type of propositions. Its extension with inductive types is the logic of Coq and, with changes, of Lean.
- [Inductively defined types](https://doi.org/10.1007/3-540-52335-9_47) - Thierry Coquand and Christine Paulin, 1990, chapter, COLOG-88. Adds inductive types, each with its constructors and its recursor, to the calculus of constructions.
- [A simplification of Girard's paradox](https://doi.org/10.1007/BFb0014058) - Antonius J. C. Hurkens, 1995, chapter, Typed Lambda Calculi and Applications, TLCA 1995. A short term of type False in a type theory with a type of all types, which makes Girard's paradox of 1972 small enough to check by hand.
- **Interprétation fonctionnelle et élimination des coupures de l'arithmétique d'ordre supérieur** - Jean-Yves Girard, 1972, thesis, Université Paris VII (thèse d'État). The thesis that introduces System F, the polymorphic lambda calculus, and shows that a type theory with a type of all types is inconsistent (Girard's paradox).
- [Natural Number Game](https://adam.math.hhu.de/#/g/leanprover-community/nng4) - Kevin Buzzard and Mohammad Pedramfar, 2023, web page (free), Lean Game Server, Heinrich Heine University Düsseldorf. A game in the browser that builds the natural numbers in Lean 4 from zero and successor, and proves the rules of addition, multiplication and order with a few tactics.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura and others, 2024, web page (free), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.

### 3. Tactic proofs and term proofs

[Read the chapter online](https://math3.tamnd.com/read/f4/tactic-and-term-proofs/).

Key ideas: tactic state, proof term, tactic proof, term proof, elaboration, kernel, de Bruijn criterion, standard axioms.

- [Edinburgh LCF: A Mechanised Logic of Computation](https://doi.org/10.1007/3-540-09724-4) - Michael J. Gordon, Robin Milner and others, 1979, book, Springer. The system LCF and its language ML. Theorems form an abstract type that only the rules of inference can make, and tactics and tacticals build proofs backwards from a goal.
- [Axiom of choice and complementation](https://doi.org/10.1090/S0002-9939-1975-0373893-X) - Radu Diaconescu, 1975, article (free), Proceedings of the American Mathematical Society. Shows that a topos in which the axiom of choice holds is Boolean. Read in logic, the axiom of choice gives the law of the excluded middle.
- [The challenge of computer mathematics](https://doi.org/10.1098/rsta.2005.1650) - Henk Barendregt and Freek Wiedijk, 2005, article (free), Philosophical Transactions of the Royal Society A. A survey of proof assistants. It names the de Bruijn criterion, that a proof assistant should make proofs that a small independent program can check.
- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, article (free), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura and Sebastian Ullrich, 2021, chapter (free), Automated Deduction, CADE 28. The design of Lean 4.
- [The mathematical language AUTOMATH, its usage, and some of its extensions](https://doi.org/10.1007/BFb0060623) - N. G. de Bruijn, 1970, chapter, Symposium on Automatic Demonstration. The first description in print of Automath, the language for mathematics that de Bruijn started in Eindhoven in 1967, in which a computer checks each line of a proof.
- [Choice implies excluded middle](https://doi.org/10.1002/malq.19780242514) - N. D. Goodman and J. Myhill, 1978, article, Zeitschrift für mathematische Logik und Grundlagen der Mathematik. A one page proof, found apart from Diaconescu, that the axiom of choice in constructive set theory gives the excluded middle.
- [Natural Number Game](https://adam.math.hhu.de/#/g/leanprover-community/nng4) - Kevin Buzzard and Mohammad Pedramfar, 2023, web page (free), Lean Game Server, Heinrich Heine University Düsseldorf. A game in the browser that builds the natural numbers in Lean 4 from zero and successor, and proves the rules of addition, multiplication and order with a few tactics.
- [The Mechanics of Proof](https://hrmacbeth.github.io/math2001/) - Heather Macbeth, 2023, lecture notes (free). A first course in proofs with each proof written in Lean 4 and Mathlib, next to the proof in words.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura and others, 2024, web page (free), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.

### 4. Structures, classes and instances

[Read the chapter online](https://math3.tamnd.com/read/f4/structures-and-classes/).

Key ideas: structure, subtype, bundled, type class, instance, instance search, algebraic hierarchy, coercion and 1 more.

- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, article (free), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [Tabled typeclass resolution](https://arxiv.org/abs/2001.04301) - Daniel Selsam, Sebastian Ullrich and others, 2020, article (free), arXiv:2001.04301. The instance search of Lean 4. A table of solved goals avoids the exponential cost of towers of diamonds and the loops of cycles of instances.
- [How to make ad-hoc polymorphism less ad hoc](https://doi.org/10.1145/75277.75283) - Philip Wadler and Stephen Blott, 1989, article, Conference Record of the 16th ACM Symposium on Principles of Programming Languages (POPL 1989). The paper that brought type classes into functional programming, as the design for overloading in Haskell.
- [Packaging mathematical structures](https://doi.org/10.1007/978-3-642-03359-9_23) - François Garillot, Georges Gonthier and others, 2009, article, Theorem Proving in Higher Order Logics (TPHOLs 2009), Lecture Notes in Computer Science 5674. Packed classes, the design of the algebraic hierarchy of the Mathematical Components library in Coq, with records, coercions and type inference.
- [Competing inheritance paths in dependent type theory: a case study in functional analysis](https://doi.org/10.1007/978-3-030-51054-1_1) - Reynald Affeldt, Cyril Cohen and others, 2020, article, Automated Reasoning (IJCAR 2020), Lecture Notes in Computer Science 12167. Diamonds in hierarchies of structures, and forgetful inheritance, the pattern that keeps the two paths of a diamond definitionally equal.
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) - Jeremy Avigad and Patrick Massot, 2020, web page (free), leanprover-community. A tutorial on proofs in Lean with Mathlib, from calculations and logic to sets, functions, structures, linear algebra and analysis. First written for Lean 3 in 2020 and moved to Lean 4 since; it comes with a project to download and work in.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura and others, 2024, web page (free), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.

### 5. The layout and the naming conventions of Mathlib

[Read the chapter online](https://math3.tamnd.com/read/f4/mathlib-layout/).

Key ideas: Mathlib, import graph, namespace, naming convention.

- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, article (free), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [Growing Mathlib: maintenance of a large scale mathematical library](https://arxiv.org/abs/2508.21593) - Anne Baanen, Matthew Robert Ballard and others, 2025, article (free), arXiv:2508.21593. How Mathlib stays whole while it grows. Review by about 30 maintainers and a merge bot, deprecations with a grace period of several months, linters, refactors that cut the build time, and tools for triage.
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) - Jeremy Avigad and Patrick Massot, 2020, web page (free), leanprover-community. A tutorial on proofs in Lean with Mathlib, from calculations and logic to sets, functions, structures, linear algebra and analysis. First written for Lean 3 in 2020 and moved to Lean 4 since; it comes with a project to download and work in.
- [Mathlib porting status](https://leanprover-community.github.io/mathlib-port-status/) - The Lean community, 2023, web page (free), leanprover-community. The page that followed the port of Mathlib from Lean 3 to Lean 4, file by file. It says that the port was declared complete on 16 July 2023.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura and others, 2024, web page (free), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.

### 6. Finding lemmas

[Read the chapter online](https://math3.tamnd.com/read/f4/lemma-search/).

Key ideas: library search, search by pattern.

- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, article (free), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [A Semantic Search Engine for Mathlib4](https://arxiv.org/abs/2403.13310) - Guoxiong Gao, Haocheng Ju and others, 2024, article (free), arXiv:2403.13310. The search engine LeanSearch. The formal statements of Mathlib are translated into informal ones, the pairs are stored in a database, and a query in words is augmented and matched by semantic search. It also gives a benchmark of search engines for Mathlib.
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) - Jeremy Avigad and Patrick Massot, 2020, web page (free), leanprover-community. A tutorial on proofs in Lean with Mathlib, from calculations and logic to sets, functions, structures, linear algebra and analysis. First written for Lean 3 in 2020 and moved to Lean 4 since; it comes with a project to download and work in.
- [Loogle: search Lean and Mathlib by the form of a statement](https://loogle.lean-lang.org/) - Joachim Breitner, 2026, software (free). The search service by constants, name parts, subexpression patterns with holes and metavariables, and the shape of the conclusion; filters separated by commas must all match. Source at https://github.com/nomeata/loogle. The service runs its own revision of Mathlib, not the pin of this book.
- [LeanSearchClient: search engines for Lean from within Lean](https://github.com/leanprover-community/LeanSearchClient) - Siddhartha Gadgil, 2026, software (free). The commands.
- [Library search, the tactics exact? and apply? (Lean/Meta/Tactic/LibrarySearch.lean)](https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Meta/Tactic/LibrarySearch.lean) - Gabriel Ebner, Joe Hendrix and others, 2026, software (free). The source of exact? and apply? in Lean 4. The conclusions of the imported declarations go into a lazy discrimination tree, with each iff split into its two directions and deprecated names left out; each candidate is applied to the goal, and solve_by_elim closes the new goals from the hypotheses, to depth 6.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 7. Automation

[Read the chapter online](https://math3.tamnd.com/read/f4/automation/).

Key ideas: simp set, normal form, decision procedure, certificate, Farkas lemma.

- **Beiträge zur Theorie der linearen Ungleichungen** - Theodore S. Motzkin, 1936, book, Azriel. In German. Dissertation, University of Basel. Takes up the elimination method of Fourier again and proves theorems of the alternative for linear inequalities. An English translation appeared as RAND Corporation Translation 22 (1952).
- **Solution d'une question particulière du calcul des inégalités** - Joseph Fourier, 1826, article (free), Nouveau Bulletin des Sciences par la Société Philomatique de Paris. In French. Describes the elimination of one variable at a time from a system of linear inequalities. Reprinted in the second volume of the works of Fourier (Paris, 1890), 317-328.
- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, article (free), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura and Sebastian Ullrich, 2021, chapter (free), Automated Deduction, CADE 28. The design of Lean 4.
- [Aesop: White-Box Best-First Proof Search for Lean](https://doi.org/10.1145/3573105.3575671) - Jannis Limperg and Asta Halkjær From, 2023, paper (free), Proceedings of the 12th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2023). Describes the Aesop tactic of Lean 4, a best-first search over a tree of goals with safe rules, unsafe rules with success probabilities, and normalization rules, and the script that it can print.
- [Theorie der einfachen Ungleichungen](https://doi.org/10.1515/crll.1902.124.1) - Julius Farkas, 1902, article, Journal für die reine und angewandte Mathematik. In German. Proves that a system of homogeneous linear inequalities implies a further inequality exactly when that inequality is a nonnegative combination of the system, the lemma that now carries the name of Farkas.
- **Über die Vollständigkeit eines gewissen Systems der Arithmetik ganzer Zahlen, in welchem die Addition als einzige Operation hervortritt** - Mojżesz Presburger, 1929, paper, Comptes Rendus du I Congrès des Mathématiciens des Pays Slaves (Warszawa). In German. Shows by elimination of quantifiers that the first-order theory of the integers with addition and order, but without multiplication, is complete and decidable.
- [Fast Decision Procedures Based on Congruence Closure](https://doi.org/10.1145/322186.322198) - Greg Nelson and Derek C. Oppen, 1980, article, Journal of the ACM. Decides the quantifier-free theory of equality with uninterpreted functions by congruence closure on a graph of terms, and extends the method to the theory of list structure with car, cdr and cons.
- [The Omega test: a fast and practical integer programming algorithm for dependence analysis](https://doi.org/10.1145/125826.125848) - William Pugh, 1991, paper, Proceedings of the 1991 ACM/IEEE Conference on Supercomputing (Supercomputing '91). Decides systems of linear equations and inequalities over the integers. Equalities are solved first; then variables are eliminated as in Fourier-Motzkin, with the real shadow, the dark shadow and, when these differ, a search over the grey shadow. The omega tactic of Lean is named after this test.
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) - Jeremy Avigad and Patrick Massot, 2020, web page (free), leanprover-community. A tutorial on proofs in Lean with Mathlib, from calculations and logic to sets, functions, structures, linear algebra and analysis. First written for Lean 3 in 2020 and moved to Lean 4 since; it comes with a project to download and work in.

### 8. Sets, functions and quotients in Lean

[Read the chapter online](https://math3.tamnd.com/read/f4/sets-functions-quotients/).

Key ideas: set as a predicate, bundled bijection, finset, setoid, quotient type, quotient lift, function extensionality, propositional extensionality.

- **Foundations of Constructive Analysis** - Errett Bishop, 1967, book, McGraw-Hill. Analysis without the law of the excluded middle. It defines a set by the rule that constructs its members together with the relation of equality between them, the idea behind setoids in type theory.
- **Intuitionistic Type Theory** - Per Martin-Löf, 1984, book, Bibliopolis. Notes by Giovanni Sambin of lectures given in Padua in June 1980. The type theory with dependent function types, dependent pairs and identity types, in which a proposition is the type of its proofs.
- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, article (free), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- **Ueber eine elementare Frage der Mannigfaltigkeitslehre** - Georg Cantor, 1891, article, Jahresbericht der Deutschen Mathematiker-Vereinigung. In German. The diagonal argument, for sequences of two letters, and the proof that the set of functions from a set to two values is larger than the set. An English translation is in Ewald's source book From Kant to Hilbert, volume 2.
- [A formulation of the simple theory of types](https://doi.org/10.2307/2266170) - Alonzo Church, 1940, article, Journal of Symbolic Logic. The simple theory of types with the lambda notation for functions, the ancestor of the function types of Lean.
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) - Jeremy Avigad and Patrick Massot, 2020, web page (free), leanprover-community. A tutorial on proofs in Lean with Mathlib, from calculations and logic to sets, functions, structures, linear algebra and analysis. First written for Lean 3 in 2020 and moved to Lean 4 since; it comes with a project to download and work in.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura and others, 2024, web page (free), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.

### 9. Formalizing a chapter of A1 end to end

[Read the chapter online](https://math3.tamnd.com/read/f4/formalizing-linear-maps/).

Key ideas: formalization, formal statement.

- [Linear Algebra Done Right](https://linear.axler.net/) - Sheldon Axler, 2024, book (free), Springer. [doi](https://doi.org/10.1007/978-3-031-41026-0). Free PDF from the author's site under CC BY-NC.
- [Finite-Dimensional Vector Spaces](https://doi.org/10.1007/978-1-4612-6387-6) - Paul R. Halmos, 1958, book, Van Nostrand. The book that made the abstract finite-dimensional vector space the standard course; Sections 5 to 8 treat independence, bases and dimension. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics.
- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, article (free), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) - Jeremy Avigad and Patrick Massot, 2020, web page (free), leanprover-community. A tutorial on proofs in Lean with Mathlib, from calculations and logic to sets, functions, structures, linear algebra and analysis. First written for Lean 3 in 2020 and moved to Lean 4 since; it comes with a project to download and work in.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura and others, 2024, web page (free), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.

### 10. Large projects and blueprints

[Read the chapter online](https://math3.tamnd.com/read/f4/large-projects/).

Key ideas: blueprint, dependency graph.

- [A machine-checked proof of the odd order theorem](https://inria.hal.science/hal-00816699) - Georges Gonthier, Andrea Asperti and others, 2013, paper (free), Interactive Theorem Proving (ITP 2013). [doi](https://doi.org/10.1007/978-3-642-39634-2_14). The report on the six years of work, from 2006 to September 2012, that checked the theorem of Feit and Thompson in Coq with the SSReflect language, together with the libraries on finite groups, linear algebra and Galois theory that the proof needed.
- [A formal proof of the Kepler conjecture](https://doi.org/10.1017/fmp.2017.1) - Thomas Hales, Mark Adams and others, 2017, article (free), Forum of Mathematics, Pi. The Flyspeck project, which checked Hales's proof of 1998 on the packing of spheres with the proof assistants HOL Light and Isabelle.
- [Abstraction boundaries and spec driven development in pure mathematics](https://doi.org/10.1090/bull/1831) - Johan Commelin and Adam Topaz, 2024, article (free), Bulletin of the American Mathematical Society. The two leaders of the Liquid Tensor Experiment describe how they cut the proof into parts with exact formal statements, and how a part can be proved before the objects it speaks about are built.
- [On a conjecture of Marton](https://arxiv.org/abs/2311.05762) - W. T. Gowers, Ben Green and others, 2025, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2025.201.2.5). Proves the polynomial Freiman-Ruzsa conjecture in characteristic 2. The preprint appeared on 9 November 2023, and its second version thanks the Lean project that checked the proof in three weeks.
- [leanblueprint: a plasTeX plugin to build formalization blueprints](https://github.com/PatrickMassot/leanblueprint) - Patrick Massot, 2021, software (free). The tool that turns a LaTeX blueprint with the commands \lean, \leanok and \uses into a web page and a PDF with a dependency graph coloured by the state of each node.
- [Towards a Lean proof of Fermat's Last Theorem](https://imperialcollegelondon.github.io/FLT/blueprint/) - Kevin Buzzard and Richard Taylor, 2026, web page (free), Imperial College London. The blueprint of the FLT project. Chapter 2 reduces the theorem to two statements on the Galois representation of the Frey curve; later chapters plan the modularity lifting theorems.

### 11. How math3-lean is built, linked to the book and checked

[Read the chapter online](https://math3.tamnd.com/read/f4/math3-lean/).

Key ideas: book tie, continuous integration, toolchain pin.

- [leanblueprint: a plasTeX plugin to build formalization blueprints](https://github.com/PatrickMassot/leanblueprint) - Patrick Massot, 2021, software (free). The tool that turns a LaTeX blueprint with the commands \lean, \leanok and \uses into a web page and a PDF with a dependency graph coloured by the state of each node.
- [elan: the Lean version manager](https://github.com/leanprover/elan) - The elan contributors, 2026, software (free). The small tool that installs versions of Lean and picks, in each folder, the version named in the file lean-toolchain, downloading it first if needed. Its README calls it a fork of rustup, the version manager of Rust.
- [Release notes, in: The Lean Language Reference](https://lean-lang.org/doc/reference/latest/releases/) - Lean FRO, 2026, web page (free), Lean FRO. The notes of each release of Lean 4 with its date, among them v4.35.0 of 12 October 2026, v4.36.0 of 16 November 2026 and v4.37.0 of 14 December 2026.
- [math3-lean: the Lean library of the Math 3.0 handbook](https://github.com/tamnd/math3-lean) - The math3-lean contributors, 2026, software (free). The Lake package Math3 with one library for each volume, the libraries Exercises and Solutions, the attribute book in Math3/Core/Book.lean, the programs bookexport, checkaxioms and checkimports, and the script scripts/ci.sh. Lean and Mathlib v4.36.0.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Library style guidelines](https://mathlib.org/contribute/style.html) - The mathlib Community, 2026, web page (free), Mathlib. The rules for code in Mathlib. The part on deprecation says that a renamed declaration keeps a deprecated alias to the new name, that the attribute deprecated needs the date of the deprecation, and that deprecated declarations can be deleted after six months.

## Courses

- [Math 2001 The Mechanics of Proof](https://hrmacbeth.github.io/math2001/) - Fordham University, Heather Macbeth, book, code, problems (free). Online book with exercises and paired Lean code, written for Fordham's Math 2001, that teaches proofs by calculation, logic, parity, induction, number theory, functions, sets and relations on paper and in Lean.
- [Formalising Mathematics](https://www.ma.imperial.ac.uk/~buzzard/xena/formalising-mathematics-2024/) - Imperial College London, Kevin Buzzard, code, notes, problems (free). Course handbook in Lean 4 with installation notes, Lean tips and a tactic reference, plus a repository of Lean exercise sheets that use mathlib, for final year undergraduates.

## People

The people whose works this volume cites most, and the people chosen for it.

- [Georges Gonthier](https://en.wikipedia.org/wiki/Georges_Gonthier) - Formal proof. Led the formal proofs in Coq of the four colour theorem and of the Feit-Thompson odd order theorem. Volumes: [F1](../volumes/F1-proofs.md), [F4](../volumes/F4-formal-mathematics.md), [D1](../volumes/D1-discrete-mathematics.md), [D3](../volumes/D3-graph-theory.md). Cited works: 3.
- [Johan Commelin](https://leanprover-community.github.io/teams/moderation.html) - Arithmetic geometry and formalized mathematics. Directs the Mathlib Initiative and co-wrote the Lean formalizations of perfectoid spaces, Witt vectors and the Liquid Tensor Experiment. Volumes: [F4](../volumes/F4-formal-mathematics.md), [G13](../volumes/G13-schemes.md), [T5](../volumes/T5-local-fields.md). Cited works: 4.
- [Leonardo de Moura](https://leodemoura.github.io/) - Born 1971, Automated reasoning and theorem proving. Created the Lean theorem prover and the Z3 solver, and co-wrote the Lean system papers and Theorem Proving in Lean 4 that the formal mathematics volumes use. Volumes: [F1](../volumes/F1-proofs.md), [F3](../volumes/F3-set-theory.md), [F4](../volumes/F4-formal-mathematics.md), [F7](../volumes/F7-type-theory.md). Cited works: 3.
- [Per Martin-Löf](https://www.su.se/english/profiles/pml-1.181801) - Born 1942, Type theory and logic. Developed intuitionistic type theory as a constructive foundation of mathematics, and gave a definition of random sequences, now called Martin-Löf randomness. Volumes: [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Cited works: 4.
- [Alonzo Church](https://mathshistory.st-andrews.ac.uk/Biographies/Church/) - 1903 to 1995, Logic and lambda calculus. Created the lambda calculus, stated Church's thesis, proved that first-order logic is undecidable, and wrote The Calculi of Lambda-Conversion. Volumes: [F2](../volumes/F2-logic.md), [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Cited works: 6.
- [Georg Cantor](https://mathshistory.st-andrews.ac.uk/Biographies/Cantor/) - 1845 to 1918, Set theory and real analysis. Founded set theory, proved that the rational and algebraic numbers are countable but the real numbers are not, and built the transfinite ordinal and cardinal numbers. Volumes: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F4](../volumes/F4-formal-mathematics.md), [A5](../volumes/A5-galois-theory.md), [N1](../volumes/N1-calculus.md), [N3](../volumes/N3-real-analysis.md), [N6](../volumes/N6-measure.md) and 3 more. Cited works: 9.
- [Haskell B. Curry](https://mathshistory.st-andrews.ac.uk/Biographies/Curry/) - 1900 to 1982, Combinatory logic. Developed combinatory logic in papers from the 1930s and in the book Combinatory Logic, written with Robert Feys. Volumes: [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Cited works: 4.
- [Henk Barendregt](https://www.cs.ru.nl/~henk/) - Born 1947, Lambda calculus and type theory. Wrote the monograph The Lambda Calculus, its Syntax and Semantics, and a sequel on typed lambda calculi that gives the lambda cube, a classification of type systems. Volumes: [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Cited works: 4.
- [John Myhill](https://en.wikipedia.org/wiki/John_Myhill) - 1923 to 1987, Logic and computability. Proved the Myhill isomorphism theorem of computability and, with Nerode, the theorem that characterizes regular languages, and showed with Goodman that the axiom of choice implies excluded middle. Volumes: [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md), [F9](../volumes/F9-forcing.md). Cited works: 3.
- [Sheldon Axler](https://axler.net/) - Born 1949, Linear algebra and operator theory. Wrote Linear Algebra Done Right, which builds linear algebra on linear maps and puts determinants at the end, and gives the book as a free PDF. Volumes: [S18](../volumes/S18-exponentials-and-logarithms.md), [S19](../volumes/S19-trigonometry.md), [S24](../volumes/S24-precalculus.md), [F4](../volumes/F4-formal-mathematics.md), [A1](../volumes/A1-linear-algebra.md), [A2](../volumes/A2-advanced-linear-algebra.md), [N2](../volumes/N2-multivariable-calculus.md), [N5](../volumes/N5-complex-analysis.md). Cited works: 3.
- **Assia Mahboubi** - Volumes: [F4](../volumes/F4-formal-mathematics.md). Cited works: 3.
- **Alexey Solovyev** - Volumes: [S7](../volumes/S7-shapes-area-and-volume.md), [F1](../volumes/F1-proofs.md), [F4](../volumes/F4-formal-mathematics.md). Cited works: 2.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Loogle: search Lean and Mathlib by the form of a statement](https://loogle.lean-lang.org/) - Joachim Breitner, 2026, software (free). The search service by constants, name parts, subexpression patterns with holes and metavariables, and the shape of the conclusion; filters separated by commas must all match. Source at https://github.com/nomeata/loogle. The service runs its own revision of Mathlib, not the pin of this book.
- [Towards a Lean proof of Fermat's Last Theorem](https://imperialcollegelondon.github.io/FLT/blueprint/) - Kevin Buzzard and Richard Taylor, 2026, web page (free), Imperial College London. The blueprint of the FLT project. Chapter 2 reduces the theorem to two statements on the Galois representation of the Frey curve; later chapters plan the modularity lifting theorems.
- [elan: the Lean version manager](https://github.com/leanprover/elan) - The elan contributors, 2026, software (free). The small tool that installs versions of Lean and picks, in each folder, the version named in the file lean-toolchain, downloading it first if needed. Its README calls it a fork of rustup, the version manager of Rust.
- [LeanSearchClient: search engines for Lean from within Lean](https://github.com/leanprover-community/LeanSearchClient) - Siddhartha Gadgil, 2026, software (free). The commands.
- [Library search, the tactics exact? and apply? (Lean/Meta/Tactic/LibrarySearch.lean)](https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Meta/Tactic/LibrarySearch.lean) - Gabriel Ebner, Joe Hendrix and others, 2026, software (free). The source of exact? and apply? in Lean 4. The conclusions of the imported declarations go into a lazy discrimination tree, with each iff split into its two directions and deprecated names left out; each candidate is applied to the goal, and solve_by_elim closes the new goals from the hypotheses, to depth 6.
- [Lean community website](https://leanprover-community.github.io/) - The Lean community, 2026, web page (free), leanprover-community. The pages on how to install Lean and Mathlib, how to meet the community on the Zulip chat (with the channel "new members"), and how to make a minimal working example (mwe.html).
- [Release notes, in: The Lean Language Reference](https://lean-lang.org/doc/reference/latest/releases/) - Lean FRO, 2026, web page (free), Lean FRO. The notes of each release of Lean 4 with its date, among them v4.35.0 of 12 October 2026, v4.36.0 of 16 November 2026 and v4.37.0 of 14 December 2026.
- [math3-lean: the Lean library of the Math 3.0 handbook](https://github.com/tamnd/math3-lean) - The math3-lean contributors, 2026, software (free). The Lake package Math3 with one library for each volume, the libraries Exercises and Solutions, the attribute book in Math3/Core/Book.lean, the programs bookexport, checkaxioms and checkimports, and the script scripts/ci.sh. Lean and Mathlib v4.36.0.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Library style guidelines](https://mathlib.org/contribute/style.html) - The mathlib Community, 2026, web page (free), Mathlib. The rules for code in Mathlib. The part on deprecation says that a renamed declaration keeps a deprecated alias to the new name, that the attribute deprecated needs the date of the deprecation, and that deprecated declarations can be deleted after six months.
- [Growing Mathlib: maintenance of a large scale mathematical library](https://arxiv.org/abs/2508.21593) - Anne Baanen, Matthew Robert Ballard and others, 2025, article (free), arXiv:2508.21593. How Mathlib stays whole while it grows. Review by about 30 maintainers and a merge bot, deprecations with a grace period of several months, linters, refactors that cut the build time, and tools for triage.
- [On a conjecture of Marton](https://arxiv.org/abs/2311.05762) - W. T. Gowers, Ben Green and others, 2025, article (free), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2025.201.2.5). Proves the polynomial Freiman-Ruzsa conjecture in characteristic 2. The preprint appeared on 9 November 2023, and its second version thanks the Lean project that checked the proof in three weeks.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura and others, 2024, web page (free), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.
- [Abstraction boundaries and spec driven development in pure mathematics](https://doi.org/10.1090/bull/1831) - Johan Commelin and Adam Topaz, 2024, article (free), Bulletin of the American Mathematical Society. The two leaders of the Liquid Tensor Experiment describe how they cut the proof into parts with exact formal statements, and how a part can be proved before the objects it speaks about are built.
- [A Semantic Search Engine for Mathlib4](https://arxiv.org/abs/2403.13310) - Guoxiong Gao, Haocheng Ju and others, 2024, article (free), arXiv:2403.13310. The search engine LeanSearch. The formal statements of Mathlib are translated into informal ones, the pairs are stored in a database, and a query in words is augmented and matched by semantic search. It also gives a benchmark of search engines for Mathlib.
- [Natural Number Game](https://adam.math.hhu.de/#/g/leanprover-community/nng4) - Kevin Buzzard and Mohammad Pedramfar, 2023, web page (free), Lean Game Server, Heinrich Heine University Düsseldorf. A game in the browser that builds the natural numbers in Lean 4 from zero and successor, and proves the rules of addition, multiplication and order with a few tactics.
- [Aesop: White-Box Best-First Proof Search for Lean](https://doi.org/10.1145/3573105.3575671) - Jannis Limperg and Asta Halkjær From, 2023, paper (free), Proceedings of the 12th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2023). Describes the Aesop tactic of Lean 4, a best-first search over a tree of goals with safe rules, unsafe rules with success probabilities, and normalization rules, and the script that it can print.
- [The Mechanics of Proof](https://hrmacbeth.github.io/math2001/) - Heather Macbeth, 2023, lecture notes (free). A first course in proofs with each proof written in Lean 4 and Mathlib, next to the proof in words.
- [Mathlib porting status](https://leanprover-community.github.io/mathlib-port-status/) - The Lean community, 2023, web page (free), leanprover-community. The page that followed the port of Mathlib from Lean 3 to Lean 4, file by file. It says that the port was declared complete on 16 July 2023.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura and Sebastian Ullrich, 2021, chapter (free), Automated Deduction, CADE 28. The design of Lean 4.
- [leanblueprint: a plasTeX plugin to build formalization blueprints](https://github.com/PatrickMassot/leanblueprint) - Patrick Massot, 2021, software (free). The tool that turns a LaTeX blueprint with the commands \lean, \leanok and \uses into a web page and a PDF with a dependency graph coloured by the state of each node.
- [Competing inheritance paths in dependent type theory: a case study in functional analysis](https://doi.org/10.1007/978-3-030-51054-1_1) - Reynald Affeldt, Cyril Cohen and others, 2020, article, Automated Reasoning (IJCAR 2020), Lecture Notes in Computer Science 12167. Diamonds in hierarchies of structures, and forgetful inheritance, the pattern that keeps the two paths of a diamond definitionally equal.
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) - Jeremy Avigad and Patrick Massot, 2020, web page (free), leanprover-community. A tutorial on proofs in Lean with Mathlib, from calculations and logic to sets, functions, structures, linear algebra and analysis. First written for Lean 3 in 2020 and moved to Lean 4 since; it comes with a project to download and work in.
- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, article (free), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [Tabled typeclass resolution](https://arxiv.org/abs/2001.04301) - Daniel Selsam, Sebastian Ullrich and others, 2020, article (free), arXiv:2001.04301. The instance search of Lean 4. A table of solved goals avoids the exponential cost of towers of diamonds and the loops of cycles of instances.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Tactic`, `Mathlib/Logic`, `Mathlib/LinearAlgebra` (`Mathlib/LinearAlgebra/Dimension` for rank-nullity), `Mathlib/Data`; the volume is a guide to the library as a whole.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `185b47e`, 27 December 2026, release v0.1.62. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
