# F13 Proof Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/F13-proof-theory.md).

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F13

Graduate. Status: released. Size: 525 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/f13/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/F13-proof-theory.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/F13-proof-theory.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/F13-proof-theory-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/F13-proof-theory-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [F3 Set Theory](../volumes/F3-set-theory.md), [F5 Computability](../volumes/F5-computability.md), [F7 Type Theory](../volumes/F7-type-theory.md).

Read next: [F20 Reverse Mathematics](../volumes/F20-reverse-mathematics.md), [F22 Proof Mining](../volumes/F22-proof-mining.md).

## Why read it

Gödel showed that arithmetic cannot prove its own consistency; Gentzen then measured exactly what it lacks, an induction up to the ordinal $\varepsilon_0$. Proof theory turns proofs into objects you can transform and measure, and from that finds the true strength of a theory, the functions it can prove total, and the bounds hidden in its proofs. It opens F20 and F22.

**Milestone.** Gentzen's theorem: Peano arithmetic proves transfinite induction up to each ordinal below $\varepsilon_0$ but not up to $\varepsilon_0$; so PA is consistent relative to that induction, and its provably total functions are those dominated by the fast-growing hierarchy below $\varepsilon_0$.

## Start here

The books that most chapters of this volume cite.

- [Proofs and Computations](https://doi.org/10.1017/CBO9781139031905) - Helmut Schwichtenberg and Stanley S. Wainer, 2012, book, Cambridge University Press. A textbook on proof theory and computability. It treats recursive functions with ordinal bounds, Gödel's theorems, and the provably recursive functions of arithmetic by means of ordinals below epsilon-zero.
- [Proof Theory: The First Step into Impredicativity](https://doi.org/10.1007/978-3-540-69319-2) - Wolfram Pohlers, 2009, book, Springer. A textbook on ordinal analysis with infinite derivations. It has the ordinal of arithmetic with the boundedness theorem, and goes on to larger ordinals and stronger theories.
- [Metamathematics of First-Order Arithmetic](https://doi.org/10.1007/978-3-662-22156-3) - Petr Hájek and Pavel Pudlák, 1993, book, Springer. The standard book on the fragments of Peano arithmetic. It treats induction and collection for classes of formulas, partial truth definitions, provably recursive functions and bounded arithmetic.
- **Proof Theory** - Gaisi Takeuti, 1987, book, North-Holland. A textbook of the sequent calculus. The first chapter has first-order logic, with cut elimination, the midsequent theorem and interpolation by the method of Maehara. The second has the consistency of Peano arithmetic.

## Chapters

### 1. Hilbert's program and what remains of it

[Read the chapter online](https://math3.tamnd.com/read/f13/hilberts-program/).

Key ideas: Hilbert's program, finitary proof, primitive recursive arithmetic, conservative extension, speed-up of proofs.

- **Grundlagen der Mathematik II** - David Hilbert and Paul Bernays, 1939, book, Springer. The second volume of the foundations of mathematics. It gives the first full proof of Gödel's second incompleteness theorem, from conditions on the provability predicate.
- [Grundlagen der Mathematik I](https://doi.org/10.1007/978-3-642-86894-8) - David Hilbert and Paul Bernays, 1968, book, Springer. Second edition of the first volume, which appeared in 1934. It has the finitary point of view and recursive arithmetic without quantifiers.
- [Aspects of Incompleteness](https://doi.org/10.1017/9781316716854) - Per Lindström, 2017, book, Cambridge University Press. Incompleteness, interpretability, partial conservativity and the length of proofs for theories that contain Peano arithmetic. First published in 1997.
- [Hilbert's Program Then and Now](https://arxiv.org/abs/math/0508572) - Richard Zach, 2007, article (free), Philosophy of Logic. [doi](https://doi.org/10.1016/B978-044451541-4/50014-2). A survey of the history of the program, of the discussion of the word finitary, and of the work in proof theory that came from it.
- [Über das Unendliche](https://doi.org/10.1007/BF01206605) - David Hilbert, 1926, article, Mathematische Annalen. The printed form of a lecture of 1925. It explains real and ideal statements, compares the infinite with the ideal points of geometry, and asks for a finite proof of consistency.
- [Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I](https://doi.org/10.1007/BF01700692) - Kurt Gödel, 1931, article, Monatshefte für Mathematik und Physik. In German. The paper of the incompleteness theorems. It codes formulas and proofs by numbers, defines the relation "x is a proof of y" in a list of definitions by recursion, and builds a sentence that says of itself that it is not provable.
- [Arithmetization of metamathematics in a general setting](https://doi.org/10.4064/fm-49-1-35-92) - Solomon Feferman, 1960, article, Fundamenta Mathematicae. Studies how the consistency statement of a theory depends on the formula that defines its axioms, and gives a formula for which Peano arithmetic proves the statement.
- [Finitism](https://doi.org/10.2307/2026089) - W. W. Tait, 1981, article, The Journal of Philosophy. Argues that finitary functions are the primitive recursive functions and that finitary proofs are the proofs of primitive recursive arithmetic.

### 2. Cut elimination for first-order logic and Herbrand's theorem

[Read the chapter online](https://math3.tamnd.com/read/f13/cuts-and-herbrand/).

Key ideas: one-sided sequent calculus, negation normal form, cut rank, Herbrand's theorem, Herbrand normal form, Skolemization, midsequent theorem.

- **Proof Theory** - Gaisi Takeuti, 1987, book, North-Holland. A textbook of the sequent calculus. The first chapter has first-order logic, with cut elimination, the midsequent theorem and interpolation by the method of Maehara. The second has the consistency of Peano arithmetic.
- [Basic Proof Theory](https://doi.org/10.1017/CBO9781139168717) - A. S. Troelstra and H. Schwichtenberg, 2000, book, Cambridge University Press. The reference book on the systems of natural deduction, sequent calculi and Hilbert systems and their translations. It names the calculi G1, G2 and G3 with their classical, intuitionistic and minimal variants, proves cut elimination and normalization with bounds on the size, and treats G4ip and interpolation.
- [Mathematical Logic and Computation](https://doi.org/10.1017/9781108778756) - Jeremy Avigad, 2022, book, Cambridge University Press. A graduate textbook of logic from the side of proofs and computation. It treats cut elimination, the theorem of Herbrand, Skolemization and interpolation for first-order logic.
- [Lower bounds on Herbrand's theorem](https://doi.org/10.1090/S0002-9939-1979-0529224-9) - Richard Statman, 1979, article (free), Proceedings of the American Mathematical Society. Shows that no function with a fixed number of exponentials bounds the length of a Herbrand disjunction by the length of a proof with cuts.
- [Untersuchungen über das logische Schließen. I](https://doi.org/10.1007/BF01201353) - Gerhard Gentzen, 1935, article, Mathematische Zeitschrift. In German. Natural deduction (the calculi NJ and NK), with rules to introduce and to use each connective and quantifier, and the calculus of sequents (LJ and LK). Gentzen writes the universal quantifier as an upside-down A.
- [Untersuchungen über das logische Schließen. II](https://doi.org/10.1007/BF01201363) - Gerhard Gentzen, 1935, article, Mathematische Zeitschrift. In German. The second part of the paper. It applies the Hauptsatz to prove the consistency of predicate logic, a decision procedure for intuitionistic propositional logic and a sharpened form of the Hauptsatz, and it proves that the calculi of natural deduction, of sequents and of Hilbert style derive the same formulas.
- [Three uses of the Herbrand-Gentzen theorem in relating model theory and proof theory](https://doi.org/10.2307/2963594) - William Craig, 1957, article, Journal of Symbolic Logic. The interpolation theorem for first-order logic, proved from the theorem of Herbrand and Gentzen.
- [Normal derivability in classical logic](https://doi.org/10.1007/BFb0079691) - W. W. Tait, 1968, chapter, The Syntax and Semantics of Infinitary Languages. The one-sided calculus for finite sets of formulas in which negation is an operation, with cut elimination for finite and for infinite derivations.
- [Proof theory: some applications of cut-elimination](https://doi.org/10.1016/S0049-237X(08)71124-8) - Helmut Schwichtenberg, 1977, chapter, Handbook of Mathematical Logic. Cut elimination for a one-sided calculus with finite sets of formulas, with bounds on the height, for first-order logic and for arithmetic with the omega-rule, and what follows for the functions that arithmetic proves total.
- [Lower bounds for increasing complexity of derivations after cut elimination](https://doi.org/10.1007/BF01629444) - V. P. Orevkov, 1982, article, Journal of Soviet Mathematics. The English translation of a Russian paper of 1979. A sequence of formulas with short derivations with cuts, for which each derivation without cuts is larger than each fixed tower of exponentials.
- [On Herbrand's theorem](https://doi.org/10.1007/3-540-60178-3_85) - Samuel R. Buss, 1995, chapter, Logic and Computational Complexity. Surveys several forms of the theorem of Herbrand, proves by cut elimination the form for all formulas, and discusses the thesis of 1930.
- [An introduction to proof theory](https://doi.org/10.1016/S0049-237X(98)80016-5) - Samuel R. Buss, 1998, chapter, Handbook of Proof Theory. Propositional and first-order proof systems, cut elimination with its bounds, the theorem of Herbrand, interpolation and resolution.
- [Recherches sur la théorie de la démonstration](https://www.numdam.org/item/THESE_1930__110__1_0/) - Jacques Herbrand, 1930, thesis (free), Université de Paris. In French, 136 pages. Chapter 5 has the theorem that reduces a proof in first-order logic to a proof in propositional logic.

### 3. Ordinal notations up to ε₀

[Read the chapter online](https://math3.tamnd.com/read/f13/ordinal-notations/).

Key ideas: ordinal notation, natural sum, norm of an ordinal notation, fundamental sequence, schema of transfinite induction, multiset order.

- [Proofs and Computations](https://doi.org/10.1017/CBO9781139031905) - Helmut Schwichtenberg and Stanley S. Wainer, 2012, book, Cambridge University Press. A textbook on proof theory and computability. It treats recursive functions with ordinal bounds, Gödel's theorems, and the provably recursive functions of arithmetic by means of ordinals below epsilon-zero.
- [A Uniform Approach to Fundamental Sequences and Hierarchies](https://doi.org/10.1002/malq.19940400212) - Wilfried Buchholz, Adam Cichon and others, 1994, article, Mathematical Logic Quarterly. Works out hierarchies of functions with ordinal indices from a norm on the ordinals and from fundamental sequences, and compares the two ways.
- [The Realm of Ordinal Analysis](https://doi.org/10.1017/CBO9781107325944.011) - Michael Rathjen, 1999, chapter, Sets and Proofs. A survey of ordinal analysis. It begins with the ordinal of a theory and with the problem to say which ordinal representation systems are natural.

### 4. Gentzen's consistency proof for Peano arithmetic

[Read the chapter online](https://math3.tamnd.com/read/f13/gentzen/).

Key ideas: ω-rule, infinitary derivation, boundedness theorem, proof-theoretic ordinal, Gentzen jump.

- **Proof Theory** - Gaisi Takeuti, 1987, book, North-Holland. A textbook of the sequent calculus. The first chapter has first-order logic, with cut elimination, the midsequent theorem and interpolation by the method of Maehara. The second has the consistency of Peano arithmetic.
- [Proof Theory: The First Step into Impredicativity](https://doi.org/10.1007/978-3-540-69319-2) - Wolfram Pohlers, 2009, book, Springer. A textbook on ordinal analysis with infinite derivations. It has the ordinal of arithmetic with the boundedness theorem, and goes on to larger ordinals and stronger theories.
- [Proof theory: some applications of cut-elimination](https://doi.org/10.1016/S0049-237X(08)71124-8) - Helmut Schwichtenberg, 1977, chapter, Handbook of Mathematical Logic. Cut elimination for a one-sided calculus with finite sets of formulas, with bounds on the height, for first-order logic and for arithmetic with the omega-rule, and what follows for the functions that arithmetic proves total.
- [Explaining Gentzen's consistency proof within infinitary proof theory](https://doi.org/10.1007/3-540-63385-5_29) - Wilfried Buchholz, 1997, chapter, Computational Logic and Proof Theory. Shows that the reductions of Gentzen's second consistency proof are the cut elimination for infinite derivations with the omega-rule, read through finite names of these derivations.

### 5. Provably total functions and the fast-growing hierarchy

[Read the chapter online](https://math3.tamnd.com/read/f13/provably-total/).

Key ideas: provably total function, fast-growing hierarchy, Hardy hierarchy, controlled descending sequence, reflection principle for a theory.

- [Proofs and Computations](https://doi.org/10.1017/CBO9781139031905) - Helmut Schwichtenberg and Stanley S. Wainer, 2012, book, Cambridge University Press. A textbook on proof theory and computability. It treats recursive functions with ordinal bounds, Gödel's theorems, and the provably recursive functions of arithmetic by means of ordinals below epsilon-zero.
- [Provably computable functions and the fast growing hierarchy](https://doi.org/10.1090/conm/065/891248) - Wilfried Buchholz and Stanley S. Wainer, 1987, chapter, Logic and Combinatorics. Proves by infinite derivations that the provably total functions of Peano arithmetic are those with a bound in the fast-growing hierarchy below epsilon-zero.
- [Hierarchies of provably recursive functions](https://doi.org/10.1016/S0049-237X(98)80018-9) - Matt Fairtlough and Stanley S. Wainer, 1998, chapter, Handbook of Proof Theory. A survey of the hierarchies of fast-growing functions and of the provably total functions of arithmetic and some stronger theories.

### 6. True statements that Peano arithmetic cannot prove

[Read the chapter online](https://math3.tamnd.com/read/f13/indp-unprovable/).

Key ideas: independence result, hydra game, relatively large set, Paris-Harrington principle.

- [Rapidly growing Ramsey functions](https://doi.org/10.2307/2006985) - Jussi Ketonen and Robert Solovay, 1981, article, Annals of Mathematics. Compares the numbers of the principle of Paris and Harrington with a hierarchy of fast-growing functions below epsilon_0, with combinatorial colourings of ordinals.
- [Accessible independence results for Peano arithmetic](https://doi.org/10.1112/blms/14.4.285) - Laurie Kirby and Jeff Paris, 1982, article, Bulletin of the London Mathematical Society. Proves that the statement that each Goodstein sequence reaches 0 is true but not provable in Peano arithmetic, and gives a game of the hydra with the same property.
- [A short proof of two recently discovered independence results using recursion theoretic methods](https://doi.org/10.1090/S0002-9939-1983-0687646-0) - E. A. Cichon, 1983, article, Proceedings of the American Mathematical Society. Shows with the Hardy hierarchy that Peano arithmetic does not prove that all Goodstein sequences end, and does the same for the game of the hydra.
- [An unprovable Ramsey-type theorem](https://doi.org/10.1090/S0002-9939-1992-1095225-4) - Martin Loebl and Jaroslav Nešetřil, 1992, article, Proceedings of the American Mathematical Society. Gives a short proof that Peano arithmetic does not prove the principle of Paris and Harrington.
- [Goodstein's theorem revisited](https://doi.org/10.1007/978-3-319-10103-3_9) - Michael Rathjen, 2015, chapter, Gentzen's Centenary: The Quest for Consistency. Tells how Goodstein's paper of 1944 grew out of Gentzen's consistency proof, and gives an elementary proof of the result of Kirby and Paris. A preprint is arXiv 1405.4484.

### 7. The Dialectica interpretation and realizability

[Read the chapter online](https://math3.tamnd.com/read/f13/dialectica/).

Key ideas: Heyting arithmetic, realizability, Friedman translation, Markov's principle, modified realizability, Dialectica interpretation, no-counterexample interpretation.

- [Metamathematical Investigation of Intuitionistic Arithmetic and Analysis](https://doi.org/10.1007/BFb0066739) - Anne S. Troelstra, 1973, book, Springer. Edited by A. S. Troelstra, with contributions by other authors. The standard reference on realizability, functional interpretations and their models. An appendix by W. A. Howard has the majorizable functionals.
- [Applied Proof Theory: Proof Interpretations and Their Use in Mathematics](https://doi.org/10.1007/978-3-540-77533-1) - Ulrich Kohlenbach, 2008, book, Springer. The textbook on proof mining. It treats realizability, the functional interpretation and its monotone form, with applications in analysis.
- [Gödel's functional ("Dialectica") interpretation](https://doi.org/10.1016/S0049-237X(98)80020-7) - Jeremy Avigad and Solomon Feferman, 1998, chapter, Handbook of Proof Theory. A survey of the interpretation, from arithmetic to analysis and to weak theories, with its history.

### 8. Fragments of arithmetic

[Read the chapter online](https://math3.tamnd.com/read/f13/fragments/).

Key ideas: Σₙ induction, least number principle for a class, collection schema, free cut, witnessing method.

- [Models of Peano Arithmetic](https://doi.org/10.1093/oso/9780198532132.001.0001) - Richard Kaye, 1991, book, Oxford University Press. A course on the models of first-order Peano arithmetic. It treats the order type of countable nonstandard models, overspill, the arithmetized completeness theorem, Tennenbaum's theorem and the independence results of Paris and Harrington.
- [Metamathematics of First-Order Arithmetic](https://doi.org/10.1007/978-3-662-22156-3) - Petr Hájek and Pavel Pudlák, 1993, book, Springer. The standard book on the fragments of Peano arithmetic. It treats induction and collection for classes of formulas, partial truth definitions, provably recursive functions and bounded arithmetic.
- [First-order proof theory of arithmetic](https://doi.org/10.1016/S0049-237X(98)80017-7) - Samuel R. Buss, 1998, chapter, Handbook of Proof Theory. Fragments of arithmetic, their provably total functions by the witnessing method, bounded arithmetic, and the incompleteness theorems.

### 9. Bounded arithmetic and polynomial time

[Read the chapter online](https://math3.tamnd.com/read/f13/bounded-arithmetic/).

Key ideas: bounded arithmetic, Parikh's theorem, smash function, bounded recursion on notation, polynomial induction.

- **Bounded Arithmetic** - Samuel R. Buss, 1986, book, Bibliopolis. The thesis of 1985 with small corrections. It defines the theories S and T of bounded arithmetic and proves the witnessing theorem.
- [Metamathematics of First-Order Arithmetic](https://doi.org/10.1007/978-3-662-22156-3) - Petr Hájek and Pavel Pudlák, 1993, book, Springer. The standard book on the fragments of Peano arithmetic. It treats induction and collection for classes of formulas, partial truth definitions, provably recursive functions and bounded arithmetic.
- [Bounded Arithmetic, Propositional Logic and Complexity Theory](https://doi.org/10.1017/CBO9780511529948) - Jan Krajíček, 1995, book, Cambridge University Press. A monograph on the theories of bounded arithmetic, the lengths of propositional proofs and circuits.
- [First-order proof theory of arithmetic](https://doi.org/10.1016/S0049-237X(98)80017-7) - Samuel R. Buss, 1998, chapter, Handbook of Proof Theory. Fragments of arithmetic, their provably total functions by the witnessing method, bounded arithmetic, and the incompleteness theorems.

### 10. Subsystems of second-order arithmetic

[Read the chapter online](https://math3.tamnd.com/read/f13/second-order-arithmetic/).

Key ideas: second-order arithmetic, recursive comprehension, ω-model, Turing ideal, arithmetical comprehension, weak König's lemma, low set, low basis theorem and 1 more.

- [Subsystems of Second Order Arithmetic](https://doi.org/10.1017/CBO9780511581007) - Stephen G. Simpson, 2009, book, Cambridge University Press. The second edition of the standard book on the five systems, their models and the theorems that are equivalent to them.
- [Reverse Mathematics](https://plato.stanford.edu/entries/reverse-mathematics/) - Benedict Eastaugh, 2024, web page (free), Stanford Encyclopedia of Philosophy. First published in 2024. A survey of the five systems, the theorems that are equivalent to them, and the history and the aims of the subject.
- [Proof Theory](https://plato.stanford.edu/entries/proof-theory/) - Michael Rathjen and Wilfried Sieg, 2024, web page (free), Stanford Encyclopedia of Philosophy. First published in 2018, revised in 2024. A survey from the programme of Hilbert to ordinal analysis, with the ordinals of the subsystems of second-order arithmetic.

### 11. Predicativity and the ordinal Γ₀

[Read the chapter online](https://math3.tamnd.com/read/f13/predicativity/).

Key ideas: Veblen function, Γ₀, well-ordering principle for an ordinal function, ramified analysis, predicativity, well-quasi-order, Higman's lemma, Kruskal's tree theorem.

- [Proof Theory](https://doi.org/10.1007/978-3-642-66473-1) - Kurt Schütte, 1977, book, Springer. Translated from the German by J. N. Crossley. A textbook on proof theory with ordinals, up to predicative analysis and parts beyond it.
- [Proof Theory: The First Step into Impredicativity](https://doi.org/10.1007/978-3-540-69319-2) - Wolfram Pohlers, 2009, book, Springer. A textbook on ordinal analysis with infinite derivations. It has the ordinal of arithmetic with the boundedness theorem, and goes on to larger ordinals and stronger theories.
- [What's so special about Kruskal's theorem and the ordinal Γ₀? A survey of some results in proof theory](https://www.cis.upenn.edu/~jean/kruskal.pdf) - Jean H. Gallier, 1991, article (free), Annals of Pure and Applied Logic. [doi](https://doi.org/10.1016/0168-0072(91)90022-E). The address is the copy on the page of the author. A survey of well-quasi-orders, the theorem of Kruskal, the functions of Veblen and the link between them. An erratum is in volume 89 (1997), page 275.
- [The Veblen functions for computability theorists](https://arxiv.org/abs/0910.5442) - Alberto Marcone and Antonio Montalbán, 2011, article (free), The Journal of Symbolic Logic. [doi](https://doi.org/10.2178/jsl/1305810765). Computes from an order a falling sequence that gives the jump, for the power of omega, for the epsilon numbers and for the functions of Veblen. The statements that these operations keep well-orders are equivalent to known theories.

### 12. Beyond predicativity, in outline

[Read the chapter online](https://math3.tamnd.com/read/f13/beyond-predicativity/).

Key ideas: inductive definition, theory of one inductive definition, accessible part, ordinal collapsing function, Bachmann-Howard ordinal, Π¹₁ comprehension.

- [Proof Theory of Constructive Systems: Inductive Types and Univalence](https://arxiv.org/abs/1610.02191) - Michael Rathjen, 2017, chapter (free), Feferman on Foundations. [doi](https://doi.org/10.1007/978-3-319-63334-3_14). Compares type theories with and without W-types and univalence to set theories and to systems of second-order arithmetic, and gives their strength.
- [Impredicativity and Trees with Gap Condition: A Second Course on Ordinal Analysis](https://arxiv.org/abs/2204.09321) - Anton Freund, 2022, preprint (free). Lecture notes. They prove with operator controlled derivations that comprehension for Π¹₁ formulas without parameters does not prove the well-ordering of the ordinal of Bachmann and Howard, and apply this to trees with the condition on gaps. The second version is of 10 August 2022.
- [Proof Theory](https://plato.stanford.edu/entries/proof-theory/) - Michael Rathjen and Wilfried Sieg, 2024, web page (free), Stanford Encyclopedia of Philosophy. First published in 2018, revised in 2024. A survey from the programme of Hilbert to ordinal analysis, with the ordinals of the subsystems of second-order arithmetic.

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Pi^1_1-Comprehension as a Well-Ordering Principle](https://doi.org/10.1016/j.aim.2019.106767) - Anton Freund, 2019, article (free), Advances in Mathematics. Proves that Pi-1-1 comprehension is equivalent to a well-ordering principle on dilators, the result that the plan of F13 names.

## People

The people whose works this volume cites most, and the people chosen for it.

- **Samuel R. Buss** - Volumes: [F13](../volumes/F13-proof-theory.md), [D14](../volumes/D14-computational-complexity.md). Cited works: 5.
- [David Hilbert](https://mathshistory.st-andrews.ac.uk/Biographies/Hilbert/) - 1862 to 1943, Integral equations, invariant theory and foundations. Studied integral equations and quadratic forms in infinitely many variables, which led to the Hilbert spaces and the spectral theory of the functional analysis volumes. Volumes: [S12](../volumes/S12-geometry-and-transformations.md), [S16](../volumes/S16-euclidean-geometry.md), [S18](../volumes/S18-exponentials-and-logarithms.md), [F5](../volumes/F5-computability.md), [F8](../volumes/F8-model-theory.md), [F13](../volumes/F13-proof-theory.md), [A1](../volumes/A1-linear-algebra.md), [A4](../volumes/A4-rings.md) and 26 more. Cited works: 22.
- **Helmut Schwichtenberg** - Volumes: [F7](../volumes/F7-type-theory.md), [F13](../volumes/F13-proof-theory.md). Cited works: 5.
- **Michael Rathjen** - Volumes: [F3](../volumes/F3-set-theory.md), [F7](../volumes/F7-type-theory.md), [F13](../volumes/F13-proof-theory.md). Cited works: 4.
- **Stanley S. Wainer** - Volumes: [F13](../volumes/F13-proof-theory.md). Cited works: 3.
- **Wilfried Buchholz** - Volumes: [F13](../volumes/F13-proof-theory.md). Cited works: 3.
- **Anton Freund** - Volumes: [F13](../volumes/F13-proof-theory.md). Cited works: 2.
- [Gerhard Gentzen](https://mathshistory.st-andrews.ac.uk/Biographies/Gentzen/) - 1909 to 1945, Proof theory. Introduced natural deduction and the sequent calculus, and gave a consistency proof for the arithmetic of the natural numbers with induction. Volumes: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F7](../volumes/F7-type-theory.md), [F13](../volumes/F13-proof-theory.md). Cited works: 3.
- **Jeremy Avigad** - Volumes: [F4](../volumes/F4-formal-mathematics.md), [F7](../volumes/F7-type-theory.md), [F13](../volumes/F13-proof-theory.md), [F22](../volumes/F22-proof-mining.md), [F24](../volumes/F24-large-scale-formalization.md), [A15](../volumes/A15-finite-group-theory.md), [X13](../volumes/X13-mathematics-and-machine-learning.md). Cited works: 6.
- **Paul Bernays** - Volumes: [F5](../volumes/F5-computability.md), [F13](../volumes/F13-proof-theory.md). Cited works: 2.
- **Solomon Feferman** - Volumes: [F10](../volumes/F10-topos-theory.md), [F13](../volumes/F13-proof-theory.md), [F22](../volumes/F22-proof-mining.md). Cited works: 4.
- **W. W. Tait** - Volumes: [F7](../volumes/F7-type-theory.md), [F13](../volumes/F13-proof-theory.md). Cited works: 3.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Reverse Mathematics](https://plato.stanford.edu/entries/reverse-mathematics/) - Benedict Eastaugh, 2024, web page (free), Stanford Encyclopedia of Philosophy. First published in 2024. A survey of the five systems, the theorems that are equivalent to them, and the history and the aims of the subject.
- [Proof Theory](https://plato.stanford.edu/entries/proof-theory/) - Michael Rathjen and Wilfried Sieg, 2024, web page (free), Stanford Encyclopedia of Philosophy. First published in 2018, revised in 2024. A survey from the programme of Hilbert to ordinal analysis, with the ordinals of the subsystems of second-order arithmetic.
- [Impredicativity and Trees with Gap Condition: A Second Course on Ordinal Analysis](https://arxiv.org/abs/2204.09321) - Anton Freund, 2022, preprint (free). Lecture notes. They prove with operator controlled derivations that comprehension for Π¹₁ formulas without parameters does not prove the well-ordering of the ordinal of Bachmann and Howard, and apply this to trees with the condition on gaps. The second version is of 10 August 2022.

## Recent research in the plan

Kohlenbach's proof mining, which extracts explicit rates from proofs in analysis (F22); the study of well-ordering principles, with Freund's equivalence of $\Pi^1_1$ comprehension with a higher well-ordering principle; ordinal analyses beyond $\Pi^1_1$ comprehension (Rathjen, Arai), still not complete for full second-order arithmetic; lower bounds in proof complexity and their link to bounded arithmetic; the formal termination proof of the hydra game in Mathlib.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/SetTheory/Ordinal` (`CantorNormalForm.lean`, `Veblen.lean`, `FundamentalSequence.lean`, `Notation.lean`), `Mathlib/Logic/Hydra.lean`, `Mathlib/Computability/Primrec`, `Mathlib/Computability/Ackermann.lean`. Sequent calculi and Gentzen's proof are new work in math3-lean.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `90b7cc1`, 1 January 2027, release v0.1.98. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
