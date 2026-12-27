# F13 Proof Theory

This page in Vietnamese: [Tiếng Việt](../vi/volumes/F13-proof-theory.md).

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F13

Graduate. Status: being written. Size: 450 pages. 3 of 12 chapters written.

## Read it

- [Read online](https://math3.tamnd.com/read/f13/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/F13-proof-theory.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/F13-proof-theory.epub) - The handbook volume as an e-book, from the latest release.

## Before and after

Read first: [F3 Set Theory](../volumes/F3-set-theory.md), [F5 Computability](../volumes/F5-computability.md), [F7 Type Theory](../volumes/F7-type-theory.md).

Read next: [F20 Reverse Mathematics](../volumes/F20-reverse-mathematics.md), [F22 Proof Mining](../volumes/F22-proof-mining.md).

## Why read it

Gödel showed that arithmetic cannot prove its own consistency; Gentzen then measured exactly what it lacks, an induction up to the ordinal $\varepsilon_0$. Proof theory turns proofs into objects you can transform and measure, and from that finds the true strength of a theory, the functions it can prove total, and the bounds hidden in its proofs. It opens F20 and F22.

**Milestone.** Gentzen's theorem: Peano arithmetic proves transfinite induction up to each ordinal below $\varepsilon_0$ but not up to $\varepsilon_0$; so PA is consistent relative to that induction, and its provably total functions are those dominated by the fast-growing hierarchy below $\varepsilon_0$.

## Start here

The books that most chapters of this volume cite.

- [Mathematical Logic and Computation](https://doi.org/10.1017/9781108778756) - Jeremy Avigad, 2022, book, Cambridge University Press. A graduate textbook of logic from the side of proofs and computation. It treats cut elimination, the theorem of Herbrand, Skolemization and interpolation for first-order logic.
- [Aspects of Incompleteness](https://doi.org/10.1017/9781316716854) - Per Lindström, 2017, book, Cambridge University Press. Incompleteness, interpretability, partial conservativity and the length of proofs for theories that contain Peano arithmetic. First published in 1997.
- [Proofs and Computations](https://doi.org/10.1017/CBO9781139031905) - Helmut Schwichtenberg and Stanley S. Wainer, 2012, book, Cambridge University Press. A textbook on proof theory and computability. It treats recursive functions with ordinal bounds, Gödel's theorems, and the provably recursive functions of arithmetic by means of ordinals below epsilon-zero.
- [Basic Proof Theory](https://doi.org/10.1017/CBO9781139168717) - A. S. Troelstra and H. Schwichtenberg, 2000, book, Cambridge University Press. The reference book on the systems of natural deduction, sequent calculi and Hilbert systems and their translations. It names the calculi G1, G2 and G3 with their classical, intuitionistic and minimal variants, proves cut elimination and normalization with bounds on the size, and treats G4ip and interpolation.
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

## More works

Works that the handbook does not cite yet, chosen for this volume.

- [Proof Theory: The First Step into Impredicativity](https://doi.org/10.1007/978-3-540-69319-2) - Wolfram Pohlers, 2009, book, Springer. A course in ordinal analysis, from the ordinal of Peano arithmetic to the first impredicative theory, the theory of one inductive definition.
- [Pi^1_1-Comprehension as a Well-Ordering Principle](https://doi.org/10.1016/j.aim.2019.106767) - Anton Freund, 2019, article (free), Advances in Mathematics. Proves that Pi-1-1 comprehension is equivalent to a well-ordering principle on dilators, the result that the plan of F13 names.

## People

The people whose works this volume cites most, and the people chosen for it.

- [David Hilbert](https://mathshistory.st-andrews.ac.uk/Biographies/Hilbert/) - 1862 to 1943, Integral equations, invariant theory and foundations. Studied integral equations and quadratic forms in infinitely many variables, which led to the Hilbert spaces and the spectral theory of the functional analysis volumes. Volumes: [S12](../volumes/S12-geometry-and-transformations.md), [S16](../volumes/S16-euclidean-geometry.md), [S18](../volumes/S18-exponentials-and-logarithms.md), [F5](../volumes/F5-computability.md), [F13](../volumes/F13-proof-theory.md), [A1](../volumes/A1-linear-algebra.md), [A4](../volumes/A4-rings.md), [A5](../volumes/A5-galois-theory.md) and 22 more. Cited works: 21.
- **Helmut Schwichtenberg** - Volumes: [F7](../volumes/F7-type-theory.md), [F13](../volumes/F13-proof-theory.md). Cited works: 5.
- [Gerhard Gentzen](https://mathshistory.st-andrews.ac.uk/Biographies/Gentzen/) - 1909 to 1945, Proof theory. Introduced natural deduction and the sequent calculus, and gave a consistency proof for the arithmetic of the natural numbers with induction. Volumes: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F7](../volumes/F7-type-theory.md), [F13](../volumes/F13-proof-theory.md). Cited works: 3.
- **Paul Bernays** - Volumes: [F5](../volumes/F5-computability.md), [F13](../volumes/F13-proof-theory.md). Cited works: 2.
- **Samuel R. Buss** - Volumes: [F13](../volumes/F13-proof-theory.md), [D14](../volumes/D14-computational-complexity.md). Cited works: 3.
- **W. W. Tait** - Volumes: [F7](../volumes/F7-type-theory.md), [F13](../volumes/F13-proof-theory.md). Cited works: 3.

## Recent research in the plan

Kohlenbach's proof mining, which extracts explicit rates from proofs in analysis (F22); the study of well-ordering principles, with Freund's equivalence of $\Pi^1_1$ comprehension with a higher well-ordering principle; ordinal analyses beyond $\Pi^1_1$ comprehension (Rathjen, Arai), still not complete for full second-order arithmetic; lower bounds in proof complexity and their link to bounded arithmetic; the formal termination proof of the hydra game in Mathlib.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/SetTheory/Ordinal` (`CantorNormalForm.lean`, `Veblen.lean`, `FundamentalSequence.lean`, `Notation.lean`), `Mathlib/Logic/Hydra.lean`, `Mathlib/Computability/Primrec`, `Mathlib/Computability/Ackermann.lean`. Sequent calculi and Gentzen's proof are new work in math3-lean.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `185b47e`, 27 December 2026, release v0.1.62. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
