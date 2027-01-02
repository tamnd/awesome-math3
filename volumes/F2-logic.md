# F2 Logic

This page in Vietnamese: [Tiếng Việt](../vi/volumes/F2-logic.md).

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F2

Undergraduate, year 2. Status: released. Size: 400 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/f2/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/F2-logic.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/F2-logic.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/F2-logic-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/F2-logic-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [F1 Proofs](../volumes/F1-proofs.md).

Read next: [F5 Computability](../volumes/F5-computability.md), [F7 Type Theory](../volumes/F7-type-theory.md), [F8 Model Theory](../volumes/F8-model-theory.md), [F9 Forcing](../volumes/F9-forcing.md), [F10 Topos Theory](../volumes/F10-topos-theory.md), [A14 Lattices and Universal Algebra](../volumes/A14-lattices-universal-algebra.md).

## Why read it

F1 used logic; this volume makes logic itself the object of study. You learn what a proof is as a mathematical object, and why every consistent first-order theory has a model, a fact that gives nonstandard numbers and infinitesimals with no extra cost.

**Milestone.** Gödel's completeness theorem: a first-order theory is consistent if and only if it has a model; with its corollaries, the compactness theorem and the Löwenheim-Skolem theorems.

## Start here

The books that most chapters of this volume cite.

- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, book, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, book, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Mathematical Logic](https://doi.org/10.1007/978-3-030-73839-6) - Heinz-Dieter Ebbinghaus, Jörg Flum and others, 2021, book, Springer. A course in first-order logic with a sequent calculus, the completeness theorem, and the theorems of Lindström on the limits of first-order logic.
- [Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens](https://archive.org/details/rcin.org.pl.WA35_20448_6464_Begriffsschrift_50430) - Gottlob Frege, 1879, book (free), Louis Nebert. In German. The first formal language for logic with implication, negation and quantifiers, and rules of proof for it.
- [Models of Peano Arithmetic](https://doi.org/10.1093/oso/9780198532132.001.0001) - Richard Kaye, 1991, book, Oxford University Press. A course on the models of first-order Peano arithmetic. It treats the order type of countable nonstandard models, overspill, the arithmetized completeness theorem, Tennenbaum's theorem and the independence results of Paris and Harrington.

## Chapters

### 1. Propositional formulas and truth tables

[Read the chapter online](https://math3.tamnd.com/read/f2/propositional-formulas/).

Key ideas: propositional variable, propositional formula, formation tree, unique readability, induction on formulas, subformula, truth assignment, satisfiable and 1 more.

- [Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens](https://archive.org/details/rcin.org.pl.WA35_20448_6464_Begriffsschrift_50430) - Gottlob Frege, 1879, book (free), Louis Nebert. In German. The first formal language for logic with implication, negation and quantifiers, and rules of proof for it.
- **From Frege to Gödel: A Source Book in Mathematical Logic, 1879-1931** - Jean van Heijenoort, 1967, book, Harvard University Press. Edited by van Heijenoort. English translations of the founding papers of logic and set theory, with introductions. Russell's letter to Frege of 1902 and Frege's reply are on pages 124 to 128, and Zermelo's axioms of 1908 on pages 199 to 215.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, book, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, book, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Introduction to a general theory of elementary propositions](https://doi.org/10.2307/2370324) - Emil L. Post, 1921, article, American Journal of Mathematics. Truth tables as a method, the proof that the tautologies are exactly the provable formulas, and sets of connectives that express all others.

### 2. Normal forms, Boolean algebras and the satisfiability problem

[Read the chapter online](https://math3.tamnd.com/read/f2/boolean-algebras-sat/).

Key ideas: literal, clause, conjunctive normal form, disjunctive normal form, Boolean function, functionally complete, Boolean algebra, Lindenbaum algebra and 10 more.

- [An Investigation of the Laws of Thought, on Which Are Founded the Mathematical Theories of Logic and Probabilities](https://www.gutenberg.org/ebooks/15114) - George Boole, 1854, book (free), Walton and Maberly. Logic as an algebra of symbols, with 1 for the whole and 0 for nothing.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, book, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Introduction to Boolean Algebras](https://doi.org/10.1007/978-0-387-68436-9) - Steven Givant and Paul Halmos, 2009, book, Springer. A course on Boolean algebras for undergraduates, with atoms, filters, ultrafilters and the representation theorem of Stone.
- [Sets of independent postulates for the algebra of logic](https://doi.org/10.1090/S0002-9947-1904-1500675-4) - Edward V. Huntington, 1904, article (free), Transactions of the American Mathematical Society. Gives several sets of axioms for the algebra of logic, and proves for each set that no axiom follows from the others, by a model in which that axiom fails and the others hold.
- [The theory of representations for Boolean algebras](https://doi.org/10.1090/S0002-9947-1936-1501865-8) - Marshall H. Stone, 1936, article (free), Transactions of the American Mathematical Society. Proves that every Boolean algebra is isomorphic to an algebra of sets, and studies Boolean algebras as rings in which each element is its own square.
- [A symbolic analysis of relay and switching circuits](https://doi.org/10.1109/T-AIEE.1938.5057767) - Claude E. Shannon, 1938, article, Transactions of the American Institute of Electrical Engineers. Switches in series and in parallel compute "and" and "or", so the algebra of logic designs circuits.
- [The problem of simplifying truth functions](https://doi.org/10.1080/00029890.1952.11988183) - W. V. Quine, 1952, article, The American Mathematical Monthly. Defines the prime implicants of a truth function and shows how to find a shortest disjunctive normal form among the disjunctions of prime implicants.
- [A computing procedure for quantification theory](https://doi.org/10.1145/321033.321034) - Martin Davis and Hilary Putnam, 1960, article, Journal of the ACM. A procedure for the satisfiability of sets of clauses, with the rule for one-literal clauses, the rule for pure literals and the elimination of a variable by resolution.
- [A machine program for theorem-proving](https://doi.org/10.1145/368273.368557) - Martin Davis, George Logemann and others, 1962, article, Communications of the ACM. Replaces the elimination of a variable in the procedure of Davis and Putnam by splitting on the variable, which saves memory. The result is the DPLL procedure.
- [The complexity of theorem-proving procedures](https://doi.org/10.1145/800157.805047) - Stephen A. Cook, 1971, paper, Proceedings of the Third Annual ACM Symposium on Theory of Computing. Proves that the satisfiability of propositional formulas is as hard as every problem that a nondeterministic machine solves in polynomial time, the start of the theory of NP-completeness.
- [The intractability of resolution](https://doi.org/10.1016/0304-3975(85)90144-6) - Armin Haken, 1985, article, Theoretical Computer Science. Proves that each refutation of the pigeonhole formulas by resolution has a number of steps exponential in the number of holes.

### 3. Natural deduction for propositional logic

[Read the chapter online](https://math3.tamnd.com/read/f2/propositional-deduction/).

Key ideas: natural deduction, inference rule, derivation, discharged, derivable, introduction rule, elimination rule, reductio ad absurdum and 3 more.

- [Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens](https://archive.org/details/rcin.org.pl.WA35_20448_6464_Begriffsschrift_50430) - Gottlob Frege, 1879, book (free), Louis Nebert. In German. The first formal language for logic with implication, negation and quantifiers, and rules of proof for it.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, book, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, book, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Untersuchungen über das logische Schließen. I](https://doi.org/10.1007/BF01201353) - Gerhard Gentzen, 1935, article, Mathematische Zeitschrift. In German. Natural deduction (the calculi NJ and NK), with rules to introduce and to use each connective and quantifier, and the calculus of sequents (LJ and LK). Gentzen writes the universal quantifier as an upside-down A.
- **The formulae-as-types notion of construction** - W. A. Howard, 1980, chapter, To H. B. Curry: Essays on Combinatory Logic, Lambda Calculus and Formalism. A manuscript of 1969, printed in 1980 in the volume edited by J. P. Seldin and J. R. Hindley. It matches the proofs of natural deduction with the terms of typed lambda calculus, and reads the quantifiers as dependent types.

### 4. Soundness and completeness for propositional logic

[Read the chapter online](https://math3.tamnd.com/read/f2/propositional-completeness/).

Key ideas: soundness theorem, consistent set, maximal consistent set, Lindenbaum's lemma, completeness theorem, finitely satisfiable, compactness theorem, tree of binary strings and 1 more.

- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, book, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, book, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Introduction to a general theory of elementary propositions](https://doi.org/10.2307/2370324) - Emil L. Post, 1921, article, American Journal of Mathematics. Truth tables as a method, the proof that the tautologies are exactly the provable formulas, and sets of connectives that express all others.
- [A colour problem for infinite graphs and a problem in the theory of relations](https://doi.org/10.1016/s1385-7258(51)50053-7) - N. G. de Bruijn and Paul Erdős, 1951, article, Indagationes Mathematicae (Proceedings). An infinite graph can be coloured with k colours when each of its finite subgraphs can.
- [Three uses of the Herbrand-Gentzen theorem in relating model theory and proof theory](https://doi.org/10.2307/2963594) - William Craig, 1957, article, Journal of Symbolic Logic. The interpolation theorem for first-order logic, proved from the theorem of Herbrand and Gentzen.

### 5. First-order languages and structures

[Read the chapter online](https://math3.tamnd.com/read/f2/first-order-languages/).

Key ideas: first-order language, constant symbol, function symbol, relation symbol, term, first-order formula, free occurrence, sentence and 10 more.

- [Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens](https://archive.org/details/rcin.org.pl.WA35_20448_6464_Begriffsschrift_50430) - Gottlob Frege, 1879, book (free), Louis Nebert. In German. The first formal language for logic with implication, negation and quantifiers, and rules of proof for it.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, book, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, book, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Mathematical Logic](https://doi.org/10.1007/978-3-030-73839-6) - Heinz-Dieter Ebbinghaus, Jörg Flum and others, 2021, book, Springer. A course in first-order logic with a sequent calculus, the completeness theorem, and the theorems of Lindström on the limits of first-order logic.
- [On the algebra of logic: a contribution to the philosophy of notation](https://doi.org/10.2307/2369451) - Charles S. Peirce, 1885, article, American Journal of Mathematics. Introduces the word "quantifier" and writes the two quantifiers as a sum and a product over all objects, the long "or" and the long "and".
- [Der Wahrheitsbegriff in den formalisierten Sprachen](https://doi.org/10.1515/9783112611302-018) - Alfred Tarski, 1971, chapter, Logik-Texte: Kommentierte Auswahl zur Geschichte der modernen Logik. In German. A reprint of Tarski's paper on the concept of truth in formalized languages, which defines the satisfaction of a formula by recursion on the formula and the truth of a sentence from it.

### 6. Natural deduction for first-order logic

[Read the chapter online](https://math3.tamnd.com/read/f2/first-order-deduction/).

Key ideas: eigenvariable condition, rules for equality, first-order derivation, soundness theorem for first-order logic, consistent theory.

- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, book, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, book, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Mathematical Logic](https://doi.org/10.1007/978-3-030-73839-6) - Heinz-Dieter Ebbinghaus, Jörg Flum and others, 2021, book, Springer. A course in first-order logic with a sequent calculus, the completeness theorem, and the theorems of Lindström on the limits of first-order logic.
- [Untersuchungen über das logische Schließen. I](https://doi.org/10.1007/BF01201353) - Gerhard Gentzen, 1935, article, Mathematische Zeitschrift. In German. Natural deduction (the calculi NJ and NK), with rules to introduce and to use each connective and quantifier, and the calculus of sequents (LJ and LK). Gentzen writes the universal quantifier as an upside-down A.

### 7. Gödel's completeness theorem by Henkin's method

[Read the chapter online](https://math3.tamnd.com/read/f2/first-order-completeness/).

Key ideas: Henkin witness, Henkin theory, term model, model existence theorem, Gödel's completeness theorem.

- [First-Order Logic](https://doi.org/10.1007/978-3-642-86718-7) - Raymond M. Smullyan, 1968, book, Springer. Analytic tableaux, Hintikka sets and a proof of completeness by the search for a countermodel.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, book, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, book, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Mathematical Logic](https://doi.org/10.1007/978-3-030-73839-6) - Heinz-Dieter Ebbinghaus, Jörg Flum and others, 2021, book, Springer. A course in first-order logic with a sequent calculus, the completeness theorem, and the theorems of Lindström on the limits of first-order logic.
- [Die Vollständigkeit der Axiome des logischen Funktionenkalküls](https://doi.org/10.1007/BF01696781) - Kurt Gödel, 1930, article, Monatshefte für Mathematik und Physik. The first proof that the axioms and rules of first-order logic derive each valid formula, from Gödel's thesis.
- [A note on the Entscheidungsproblem](https://doi.org/10.2307/2269326) - Alonzo Church, 1936, article, Journal of Symbolic Logic. The proof that no effective method decides whether a formula of first-order logic is valid.
- [On computable numbers, with an application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230) - Alan M. Turing, 1937, article, Proceedings of the London Mathematical Society. Turing machines, and a second proof, independent of Church's, that validity in first-order logic is not decidable.
- [The completeness of the first-order functional calculus](https://doi.org/10.2307/2267044) - Leon Henkin, 1949, article, Journal of Symbolic Logic. The proof of completeness with new constants as witnesses and a model built from the terms, the proof of Chapter 7.

### 8. Compactness and the Löwenheim-Skolem theorems

[Read the chapter online](https://math3.tamnd.com/read/f2/compactness-lowenheim-skolem/).

Key ideas: compactness theorem for first-order logic, nonstandard model, ultraproduct, Łoś's theorem, elementary equivalence, elementary substructure, Tarski-Vaught test, elementary embedding and 2 more.

- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, book, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, book, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Mathematical Logic](https://doi.org/10.1007/978-3-030-73839-6) - Heinz-Dieter Ebbinghaus, Jörg Flum and others, 2021, book, Springer. A course in first-order logic with a sequent calculus, the completeness theorem, and the theorems of Lindström on the limits of first-order logic.
- [Über die Nicht-charakterisierbarkeit der Zahlenreihe mittels endlich oder abzählbar unendlich vieler Aussagen mit ausschliesslich Zahlenvariablen](https://doi.org/10.4064/fm-23-1-150-161) - Thoralf Skolem, 1934, article (free), Fundamenta Mathematicae. Builds a model of the true sentences of arithmetic that is not isomorphic to the natural numbers, the first nonstandard model of arithmetic.
- [Über Möglichkeiten im Relativkalkül](https://doi.org/10.1007/BF01458217) - Leopold Löwenheim, 1915, article, Mathematische Annalen. Proves, in the calculus of relatives, that a first-order sentence with an infinite model has a countable model, the first form of the downward theorem of Löwenheim and Skolem.
- [Die Vollständigkeit der Axiome des logischen Funktionenkalküls](https://doi.org/10.1007/BF01696781) - Kurt Gödel, 1930, article, Monatshefte für Mathematik und Physik. The first proof that the axioms and rules of first-order logic derive each valid formula, from Gödel's thesis.
- [Quelques remarques, théorèmes et problèmes sur les classes définissables d'algèbres](https://doi.org/10.1016/S0049-237X(09)70306-4) - Jerzy Łoś, 1955, chapter, Mathematical Interpretation of Formal Systems. Introduces the ultraproduct of structures and proves the theorem that a formula holds in an ultraproduct exactly when the set of factors in which it holds lies in the ultrafilter.
- [On extensions of elementary logic](https://doi.org/10.1111/j.1755-2567.1969.tb00356.x) - Per Lindström, 1969, article, Theoria. Proves that no logic stronger than first-order logic has both the compactness theorem and the downward theorem of Löwenheim and Skolem.

### 9. Definable sets, theories and interpretations

[Read the chapter online](https://math3.tamnd.com/read/f2/definability-theories/).

Key ideas: definable set, deductively closed theory, axiomatizable class, complete theory, theory of a structure, categorical theory, dense linear order, back and forth and 4 more.

- [A Decision Method for Elementary Algebra and Geometry](https://doi.org/10.1525/9780520348097) - Alfred Tarski, 1951, book, University of California Press. Second edition of a RAND report of 1948. Gives a procedure that decides every statement of elementary algebra and geometry over the real numbers. The edition of 1948 was prepared for publication by J. C. C. McKinsey.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, book, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, book, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Mathematical Logic](https://doi.org/10.1007/978-3-030-73839-6) - Heinz-Dieter Ebbinghaus, Jörg Flum and others, 2021, book, Springer. A course in first-order logic with a sequent calculus, the completeness theorem, and the theorems of Lindström on the limits of first-order logic.
- [Beiträge zur Begründung der transfiniten Mengenlehre](https://doi.org/10.1007/BF02124929) - Georg Cantor, 1895, article, Mathematische Annalen. In German. The first part of Cantor's last account of his set theory. It opens with his description of a set as a collection of definite and separate objects into a whole.
- [Some theorems on deducibility](https://doi.org/10.2307/1968352) - Cooper Harold Langford, 1926, article, Annals of Mathematics. Shows by elimination of quantifiers that the axioms of dense linear order, with each choice of endpoints, decide every sentence about the order.
- **Über die Vollständigkeit eines gewissen Systems der Arithmetik ganzer Zahlen, in welchem die Addition als einzige Operation hervortritt** - Mojżesz Presburger, 1929, paper, Comptes Rendus du I Congrès des Mathématiciens des Pays Slaves (Warszawa). In German. Shows by elimination of quantifiers that the first-order theory of the integers with addition and order, but without multiplication, is complete and decidable.
- [Applications of the Löwenheim-Skolem-Tarski theorem to problems of completeness and decidability](https://doi.org/10.1016/S1385-7258(54)50058-2) - Robert L. Vaught, 1954, article, Indagationes Mathematicae (Proceedings). Proves that a theory with no finite models that is categorical in some infinite size is complete, and uses the test to show that several theories are complete and decidable.
- [An application of games to the completeness problem for formalized theories](https://doi.org/10.4064/fm-49-2-129-141) - Andrzej Ehrenfeucht, 1961, article, Fundamenta Mathematicae. Describes the game of two players on two structures and proves that the second player wins the game of n rounds exactly when the structures satisfy the same sentences of quantifier rank at most n.
- [Injective endomorphisms of varieties and schemes](https://doi.org/10.2140/pjm.1969.31.1) - James Ax, 1969, article, Pacific Journal of Mathematics. Proves that an injective polynomial map of an algebraic variety into itself is surjective, with a reduction to finite fields.

### 10. Peano arithmetic and its nonstandard models

[Read the chapter online](https://math3.tamnd.com/read/f2/peano-arithmetic/).

Key ideas: Robinson arithmetic, axiom schema, induction schema, Peano arithmetic, numeral, standard model of arithmetic, bounded formula, overspill and 2 more.

- [Was sind und was sollen die Zahlen?](https://www.gutenberg.org/ebooks/21016) - Richard Dedekind, 1888, book (free), Vieweg. In German. Defines simply infinite systems, which are the Peano systems of F1 Chapter 11, proves the recursion theorem, and proves that any two such systems are isomorphic. The English translation by Wooster W. Beman, The Nature and Meaning of Numbers, is the second essay of Essays on the Theory of Numbers (1901), free at Project Gutenberg.
- [Models of Peano Arithmetic](https://doi.org/10.1093/oso/9780198532132.001.0001) - Richard Kaye, 1991, book, Oxford University Press. A course on the models of first-order Peano arithmetic. It treats the order type of countable nonstandard models, overspill, the arithmetized completeness theorem, Tennenbaum's theorem and the independence results of Paris and Harrington.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, book, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, book, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Mathematical Logic](https://doi.org/10.1007/978-3-030-73839-6) - Heinz-Dieter Ebbinghaus, Jörg Flum and others, 2021, book, Springer. A course in first-order logic with a sequent calculus, the completeness theorem, and the theorems of Lindström on the limits of first-order logic.
- [Über die Nicht-charakterisierbarkeit der Zahlenreihe mittels endlich oder abzählbar unendlich vieler Aussagen mit ausschliesslich Zahlenvariablen](https://doi.org/10.4064/fm-23-1-150-161) - Thoralf Skolem, 1934, article (free), Fundamenta Mathematicae. Builds a model of the true sentences of arithmetic that is not isomorphic to the natural numbers, the first nonstandard model of arithmetic.
- **The principles of arithmetic, presented by a new method** - Giuseppe Peano, chapter. The English translation of Arithmetices principia, nova methodo exposita (Turin, Fratres Bocca, 1889), in which Peano states his axioms for the natural numbers in a new logical notation.
- **Über die Vollständigkeit eines gewissen Systems der Arithmetik ganzer Zahlen, in welchem die Addition als einzige Operation hervortritt** - Mojżesz Presburger, 1929, paper, Comptes Rendus du I Congrès des Mathématiciens des Pays Slaves (Warszawa). In German. Shows by elimination of quantifiers that the first-order theory of the integers with addition and order, but without multiplication, is complete and decidable.
- [On the restricted ordinal theorem](https://doi.org/10.2307/2268019) - R. L. Goodstein, 1944, article, Journal of Symbolic Logic. Introduces the sequences now named for Goodstein and proves that each of them reaches 0, by an argument with ordinals.
- [A mathematical incompleteness in Peano arithmetic](https://doi.org/10.1016/S0049-237X(08)71130-3) - Jeff Paris and Leo Harrington, 1977, chapter, Handbook of Mathematical Logic. States a strengthened finite Ramsey theorem that is true in the natural numbers and not provable in Peano arithmetic, the first such statement of a combinatorial kind.
- [Accessible independence results for Peano arithmetic](https://doi.org/10.1112/blms/14.4.285) - Laurie Kirby and Jeff Paris, 1982, article, Bulletin of the London Mathematical Society. Proves that the statement that each Goodstein sequence reaches 0 is true but not provable in Peano arithmetic, and gives a game of the hydra with the same property.

### 11. A statement of the incompleteness theorems, with the road to F5

[Read the chapter online](https://math3.tamnd.com/read/f2/incompleteness/).

Key ideas: Gödel numbering, Gödel's beta function, representable function, diagonal lemma, undefinability of truth, provability predicate, incompleteness theorem.

- [Models of Peano Arithmetic](https://doi.org/10.1093/oso/9780198532132.001.0001) - Richard Kaye, 1991, book, Oxford University Press. A course on the models of first-order Peano arithmetic. It treats the order type of countable nonstandard models, overspill, the arithmetized completeness theorem, Tennenbaum's theorem and the independence results of Paris and Harrington.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, book, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [An Introduction to Gödel's Theorems](https://doi.org/10.1017/CBO9781139149105) - Peter Smith, 2013, book, Cambridge University Press. A textbook on the incompleteness theorems. It proves them in detail for Robinson arithmetic and Peano arithmetic, with the primitive recursive functions, the diagonal lemma, Rosser's theorem and the derivability conditions.
- [Mathematical Logic](https://doi.org/10.1007/978-3-030-73839-6) - Heinz-Dieter Ebbinghaus, Jörg Flum and others, 2021, book, Springer. A course in first-order logic with a sequent calculus, the completeness theorem, and the theorems of Lindström on the limits of first-order logic.
- [Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I](https://doi.org/10.1007/BF01700692) - Kurt Gödel, 1931, article, Monatshefte für Mathematik und Physik. In German. The paper of the incompleteness theorems. It codes formulas and proofs by numbers, defines the relation "x is a proof of y" in a list of definitions by recursion, and builds a sentence that says of itself that it is not provable.
- [A note on the Entscheidungsproblem](https://doi.org/10.2307/2269326) - Alonzo Church, 1936, article, Journal of Symbolic Logic. The proof that no effective method decides whether a formula of first-order logic is valid.
- [Extensions of some theorems of Gödel and Church](https://doi.org/10.2307/2269028) - J. Barkley Rosser, 1936, article, Journal of Symbolic Logic. Replaces the assumption of omega-consistency in Gödel's first incompleteness theorem by consistency, with a sentence that compares the lengths of proofs.
- [On computable numbers, with an application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230) - Alan M. Turing, 1937, article, Proceedings of the London Mathematical Society. Turing machines, and a second proof, independent of Church's, that validity in first-order logic is not decidable.
- [Der Wahrheitsbegriff in den formalisierten Sprachen](https://doi.org/10.1515/9783112611302-018) - Alfred Tarski, 1971, chapter, Logik-Texte: Kommentierte Auswahl zur Geschichte der modernen Logik. In German. A reprint of Tarski's paper on the concept of truth in formalized languages, which defines the satisfaction of a formula by recursion on the formula and the truth of a sentence from it.

## Courses

- [24.241 Logic I](https://ocw.mit.edu/courses/24-241-logic-i-fall-2009/) - MIT OpenCourseWare, Ephraim Glick, Fall 2009, exams, notes, problems, solutions (free). Lecture slides, problem sets with solutions and exams on sentential and predicate logic, truth tables, formal derivations, and soundness and completeness proofs for both systems.
- [C1.2 Gödel's Incompleteness Theorems](https://courses.maths.ox.ac.uk/course/view.php?id=6162) - University of Oxford, Robin Knight, Hilary 2026, notes, problems, solutions (free). Lecture notes and problem sheets with solutions on Gödel numbering, the diagonal lemma, undefinability of truth, the arithmetical hierarchy, both incompleteness theorems, Löb's theorem and provability logic.

## People

The people whose works this volume cites most, and the people chosen for it.

- [Alfred Tarski](https://mathshistory.st-andrews.ac.uk/Biographies/Tarski/) - 1901 to 1983, Logic, set theory and measure. Defined truth in formal languages, showed that the first-order theory of the real numbers is decidable, and with Banach proved that a sphere can be cut into finitely many pieces that form two equal spheres. Volumes: [S16](../volumes/S16-euclidean-geometry.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F5](../volumes/F5-computability.md), [F8](../volumes/F8-model-theory.md), [F9](../volumes/F9-forcing.md), [A14](../volumes/A14-lattices-universal-algebra.md), [N6](../volumes/N6-measure.md) and 2 more. Cited works: 12.
- [Kurt Gödel](https://mathshistory.st-andrews.ac.uk/Biographies/Godel/) - 1906 to 1978, Logic and set theory. Proved the completeness of first-order logic and the incompleteness of arithmetic, and showed that the axiom of choice and the generalized continuum hypothesis are consistent with the other axioms of set theory. Volumes: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md), [F8](../volumes/F8-model-theory.md), [F9](../volumes/F9-forcing.md), [F13](../volumes/F13-proof-theory.md). Cited works: 7.
- [Martin Davis](https://mathshistory.st-andrews.ac.uk/Biographies/Davis/) - 1928 to 2023, Computability and logic. Worked with Putnam and Julia Robinson on Hilbert's tenth problem, explained its negative solution in a paper, and wrote the textbook Computability and Unsolvability. Volumes: [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [D12](../volumes/D12-algorithms.md). Cited works: 5.
- [Alan M. Turing](https://mathshistory.st-andrews.ac.uk/Biographies/Turing/) - 1912 to 1954, Computability and computer science. Defined the Turing machine and the computable numbers in his 1936 paper on the Entscheidungsproblem, the model of computation that the computability and algorithm volumes start from. Volumes: [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md), [D12](../volumes/D12-algorithms.md), [C1](../volumes/C1-numerical-analysis.md), [C3](../volumes/C3-numerical-linear-algebra.md). Cited works: 4.
- [Alonzo Church](https://mathshistory.st-andrews.ac.uk/Biographies/Church/) - 1903 to 1995, Logic and lambda calculus. Created the lambda calculus, stated Church's thesis, proved that first-order logic is undecidable, and wrote The Calculi of Lambda-Conversion. Volumes: [F2](../volumes/F2-logic.md), [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Cited works: 6.
- [Emil L. Post](https://mathshistory.st-andrews.ac.uk/Biographies/Post/) - 1897 to 1954, Logic and computability. Proved propositional logic complete with truth tables, proposed a machine model of computation in 1936, studied recursively enumerable sets and degrees of unsolvability, and showed the word problem for semigroups unsolvable. Volumes: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md). Cited works: 8.
- [Georg Cantor](https://mathshistory.st-andrews.ac.uk/Biographies/Cantor/) - 1845 to 1918, Set theory and real analysis. Founded set theory, proved that the rational and algebraic numbers are countable but the real numbers are not, and built the transfinite ordinal and cardinal numbers. Volumes: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F4](../volumes/F4-formal-mathematics.md), [A5](../volumes/A5-galois-theory.md), [N1](../volumes/N1-calculus.md), [N3](../volumes/N3-real-analysis.md), [N6](../volumes/N6-measure.md) and 4 more. Cited works: 9.
- [Gerhard Gentzen](https://mathshistory.st-andrews.ac.uk/Biographies/Gentzen/) - 1909 to 1945, Proof theory. Introduced natural deduction and the sequent calculus, and gave a consistency proof for the arithmetic of the natural numbers with induction. Volumes: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F7](../volumes/F7-type-theory.md), [F13](../volumes/F13-proof-theory.md). Cited works: 3.
- [Hilary Putnam](https://en.wikipedia.org/wiki/Hilary_Putnam) - 1926 to 2016, Philosophy, logic and computability. Worked with Davis and Julia Robinson toward the proof that Hilbert's tenth problem is unsolvable, and with Davis gave the Davis-Putnam procedure for the satisfiability problem. Volumes: [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [D12](../volumes/D12-algorithms.md). Cited works: 4.
- [J. Barkley Rosser](https://en.wikipedia.org/wiki/J._Barkley_Rosser) - 1907 to 1989, Logic and lambda calculus. Proved with Church the Church-Rosser theorem of the lambda calculus, showed with Kleene that the original lambda calculus is inconsistent, and strengthened Gödel's first incompleteness theorem by Rosser's trick. Volumes: [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Cited works: 3.
- [Richard Dedekind](https://mathshistory.st-andrews.ac.uk/Biographies/Dedekind/) - 1831 to 1916, Algebraic number theory and the foundations of the numbers. Defined ideals, the ring of integers of a number field and the different, and built the real numbers from cuts of the rationals. Volumes: [S12](../volumes/S12-geometry-and-transformations.md), [S16](../volumes/S16-euclidean-geometry.md), [S18](../volumes/S18-exponentials-and-logarithms.md), [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F5](../volumes/F5-computability.md), [F12](../volumes/F12-history-of-mathematics.md) and 10 more. Cited works: 10.
- [Thoralf Skolem](https://mathshistory.st-andrews.ac.uk/Biographies/Skolem/) - 1887 to 1963, Logic, set theory and number theory. Gave the Löwenheim-Skolem theorem and Skolem's paradox, improved Zermelo's axioms of set theory, built arithmetic on recursive definitions, and constructed a nonstandard model of arithmetic. Volumes: [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [F8](../volumes/F8-model-theory.md), [F9](../volumes/F9-forcing.md), [A6](../volumes/A6-modules.md), [T2](../volumes/T2-algebraic-number-theory.md), [T8](../volumes/T8-diophantine-approximation.md). Cited works: 5.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/ModelTheory` (`Syntax.lean`, `Semantics.lean`, `Satisfiability.lean` with `FirstOrder.Language.Theory.isSatisfiable_iff_isFinitelySatisfiable` and the Löwenheim-Skolem theorems `exists_elementaryEmbedding_card_eq`), `Mathlib/Order/BooleanAlgebra`. Mathlib proves compactness through ultraproducts and has no deductive calculus; the proof system of chapters 3 and 6 and the completeness theorem are new work in math3-lean.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
