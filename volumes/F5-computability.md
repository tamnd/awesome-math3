# F5 Computability

[Awesome Math 3.0](../README.md) / [Foundations](../shelves/F-foundations.md) / F5

Undergraduate, year 3. Status: released. Size: 400 pages.

## Read it

- [Read online](https://math3.tamnd.com/read/f5/) - The handbook volume on the website, chapter by chapter.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/F5-computability.pdf) - The handbook volume as one PDF, from the latest release.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/F5-computability.epub) - The handbook volume as an e-book, from the latest release.
- [PDF in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/F5-computability-vi.pdf) - The Vietnamese edition as one PDF.
- [EPUB in Vietnamese](https://github.com/tamnd/math3-handbook/releases/latest/download/F5-computability-vi.epub) - The Vietnamese edition as an e-book.

## Before and after

Read first: [F2 Logic](../volumes/F2-logic.md).

Read next: [F13 Proof Theory](../volumes/F13-proof-theory.md), [F15 History of Modern Mathematics](../volumes/F15-history-of-modern-mathematics.md), [F21 Algorithmic Randomness](../volumes/F21-algorithmic-randomness.md), [D14 Computational Complexity](../volumes/D14-computational-complexity.md).

## Why read it

Some problems have no algorithm, and this volume proves it. You learn why no program decides whether programs halt, why no consistent theory of arithmetic proves all truths, and why no algorithm decides whether a polynomial equation has an integer solution.

**Milestone.** The theorem of Matiyasevich, Robinson, Davis and Putnam: every computably enumerable set is Diophantine, so Hilbert's tenth problem has no algorithm (Matiyasevich, 1970).

## Start here

The books that most chapters of this volume cite.

- [Computability: An Introduction to Recursive Function Theory](https://doi.org/10.1017/CBO9781139171496) - Nigel J. Cutland, 1980, book, Cambridge University Press. A textbook of computability built on the unlimited register machine of Shepherdson and Sturgis, with its programs numbered, the s-m-n theorem, the halting problem, Rice's theorem and the recursion theorem.
- **Introduction to Metamathematics** - S. C. Kleene, 1952, book, North-Holland. The standard text of recursive function theory for decades. It treats the partial recursive functions, the T predicate and the normal form, and introduces the names Church's thesis and Turing's thesis.
- **Theory of Recursive Functions and Effective Computability** - Hartley Rogers, Jr., 1967, book, McGraw-Hill. The standard text of classical recursion theory, written with informal algorithms; it treats index sets, the recursion theorem and recursively inseparable sets.
- [Turing Computability: Theory and Applications](https://doi.org/10.1007/978-3-642-31933-4) - Robert I. Soare, 2016, book, Springer. A modern text on computability with oracle machines, the jump, the arithmetical hierarchy, the limit lemma, the index sets and the priority method.
- **Computation: Finite and Infinite Machines** - Marvin L. Minsky, 1967, book, Prentice-Hall. A textbook of finite automata, Turing machines and program machines. Chapter 11 runs programs of registers with the instructions add 1 and subtract 1 or jump, and proves that two registers are enough.

## Chapters

### 1. What an algorithm is: register machines

[Read the chapter online](https://math3.tamnd.com/read/f5/register-machines/).

Key ideas: algorithm, register machine, program, configuration of a machine, trace of a computation, partial function, computable function, decidable set.

- [The Thirteen Books of Euclid's Elements](https://archive.org/details/thirteenbooksofe00eucl) - Thomas L. Heath, 1908, book (free), Cambridge University Press. The standard English translation of the Elements, in three volumes, with long notes. Book I gives the definitions, the postulates and the common notions, and proves the congruence tests, the angle sum and the theorem of Pythagoras.
- **Grundzüge der theoretischen Logik** - David Hilbert and Wilhelm Ackermann, 1928, book, Springer. In German. The first textbook of first-order logic. It asks whether validity is complete for derivations, and it calls the decision problem, a method that decides in finitely many steps whether a given formula is valid, the main problem of mathematical logic.
- **Computation: Finite and Infinite Machines** - Marvin L. Minsky, 1967, book, Prentice-Hall. A textbook of finite automata, Turing machines and program machines. Chapter 11 runs programs of registers with the instructions add 1 and subtract 1 or jump, and proves that two registers are enough.
- **The Art of Computer Programming, Volume 1: Fundamental Algorithms** - Donald E. Knuth, 1968, book, Addison-Wesley. Section 2.2.1 on stacks and queues asks which permutations one stack can produce, and shows that their number is the Catalan number.
- [Computability: An Introduction to Recursive Function Theory](https://doi.org/10.1017/CBO9781139171496) - Nigel J. Cutland, 1980, book, Cambridge University Press. A textbook of computability built on the unlimited register machine of Shepherdson and Sturgis, with its programs numbered, the s-m-n theorem, the halting problem, Rice's theorem and the recursion theorem.
- [How to program an infinite abacus](https://doi.org/10.4153/CMB-1961-032-6) - Joachim Lambek, 1961, article (free), Canadian Mathematical Bulletin. A machine with finitely many places, each holding any number of pebbles, and with two instructions, add a pebble, and take a pebble if there is one, else go elsewhere. Every partial recursive function is computed by such a program.
- [Computability of recursive functions](https://doi.org/10.1145/321160.321170) - John C. Shepherdson and Howard E. Sturgis, 1963, article (free), Journal of the ACM. The unlimited register machine, with registers that hold natural numbers and a short list of instructions, and a proof that it computes exactly the partial recursive functions. Its programs are built up from subroutines, as the macros of F5 Chapter 1.
- [A note on the Entscheidungsproblem](https://doi.org/10.2307/2269326) - Alonzo Church, 1936, article, Journal of Symbolic Logic. The proof that no effective method decides whether a formula of first-order logic is valid.
- [On computable numbers, with an application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230) - Alan M. Turing, 1937, article, Proceedings of the London Mathematical Society. Turing machines, and a second proof, independent of Church's, that validity in first-order logic is not decidable.
- [Recursive unsolvability of Post's problem of "Tag" and other topics in theory of Turing machines](https://doi.org/10.2307/1970290) - Marvin L. Minsky, 1961, article, Annals of Mathematics. Shows that a machine with two counters, each able to add 1, subtract 1 and test for 0, can simulate any Turing machine, and uses it to prove that Post's tag problem is unsolvable.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 2. Turing machines

[Read the chapter online](https://math3.tamnd.com/read/f5/turing-machines/).

Key ideas: Turing machine, configuration of a Turing machine, Turing computable, space-time diagram, multi-tape Turing machine, busy beaver function.

- **Computation: Finite and Infinite Machines** - Marvin L. Minsky, 1967, book, Prentice-Hall. A textbook of finite automata, Turing machines and program machines. Chapter 11 runs programs of registers with the instructions add 1 and subtract 1 or jump, and proves that two registers are enough.
- [Computability: An Introduction to Recursive Function Theory](https://doi.org/10.1017/CBO9781139171496) - Nigel J. Cutland, 1980, book, Cambridge University Press. A textbook of computability built on the unlimited register machine of Shepherdson and Sturgis, with its programs numbered, the s-m-n theorem, the halting problem, Rice's theorem and the recursion theorem.
- [On non-computable functions](https://doi.org/10.1002/j.1538-7305.1962.tb00480.x) - Tibor Radó, 1962, article (free), The Bell System Technical Journal. Defines the busy beaver game, the largest number of 1s that a halting machine with n states leaves on a blank tape, and proves that this function and the largest number of steps grow faster than every computable function.
- [One-tape, off-line Turing machine computations](https://doi.org/10.1016/S0019-9958(65)90399-2) - F. C. Hennie, 1965, article (free), Information and Control. Bounds the time of one-tape Turing machines from below by crossing sequences, and shows that a one-tape machine for the palindromes needs a number of steps of the order of the square of the length.
- [The determination of the value of Rado's noncomputable function Σ(k) for four-state Turing machines](https://doi.org/10.1090/S0025-5718-1983-0689479-6) - Allen H. Brady, 1983, article (free), Mathematics of Computation. Proves that the busy beaver values for four states are 13 ones and 107 steps, by a search that sorts the machines that do not halt into families and proves each family never halts.
- [Determination of the fifth Busy Beaver value](https://arxiv.org/abs/2509.12337) - The bbchallenge Collaboration, 2026, paper (free), Proceedings of the 58th Annual ACM Symposium on Theory of Computing (STOC). [doi](https://doi.org/10.1145/3798129.3806376). Proves that the largest number of steps of a halting machine with five states and two symbols is 47 176 870, by deciding the halting of each of 181 385 789 machines, with a proof checked by the Coq proof assistant.
- [Finite combinatory processes: formulation 1](https://doi.org/10.2307/2269031) - Emil L. Post, 1936, article, The Journal of Symbolic Logic. A worker moves along a row of boxes, marks or erases a box and follows a finite list of directions; a model of computation found at the same time as Turing's and very close to it.
- [On computable numbers, with an application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230) - Alan M. Turing, 1937, article, Proceedings of the London Mathematical Society. Turing machines, and a second proof, independent of Church's, that validity in first-order logic is not decidable.
- [Finite Automata and Their Decision Problems](https://doi.org/10.1147/rd.32.0114) - M. O. Rabin and D. Scott, 1959, article, IBM Journal of Research and Development. Defines finite automata as machines with a finite set of states, and proves that nondeterministic automata accept the same languages as deterministic ones.
- [The Reduction of Two-Way Automata to One-Way Automata](https://doi.org/10.1147/rd.32.0198) - J. C. Shepherdson, 1959, article, IBM Journal of Research and Development. Proves that a finite automaton whose head moves both ways over its input, without writing, accepts only the languages that one-way automata accept.
- [Recursive unsolvability of Post's problem of "Tag" and other topics in theory of Turing machines](https://doi.org/10.2307/1970290) - Marvin L. Minsky, 1961, article, Annals of Mathematics. Shows that a machine with two counters, each able to add 1, subtract 1 and test for 0, can simulate any Turing machine, and uses it to prove that Post's tag problem is unsolvable.
- [Computer studies of Turing machine problems](https://doi.org/10.1145/321264.321270) - Shen Lin and Tibor Radó, 1965, article, Journal of the ACM. Finds the busy beaver values for three states, six 1s and 21 steps, by a search with a computer over all machines and proofs that the remaining ones never halt.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 3. Primitive recursive functions and the Ackermann function

[Read the chapter online](https://math3.tamnd.com/read/f5/primitive-recursion/).

Key ideas: initial functions, primitive recursion, primitive recursive function, primitive recursive predicate, bounded minimization, LOOP program, course-of-values recursion, Ackermann-Péter function.

- [Was sind und was sollen die Zahlen?](https://www.gutenberg.org/ebooks/21016) - Richard Dedekind, 1888, book (free), Vieweg. In German. Defines simply infinite systems, which are the Peano systems of F1 Chapter 11, proves the recursion theorem, and proves that any two such systems are isomorphic. The English translation by Wooster W. Beman, The Nature and Meaning of Numbers, is the second essay of Essays on the Theory of Numbers (1901), free at Project Gutenberg.
- [Computability: An Introduction to Recursive Function Theory](https://doi.org/10.1017/CBO9781139171496) - Nigel J. Cutland, 1980, book, Cambridge University Press. A textbook of computability built on the unlimited register machine of Shepherdson and Sturgis, with its programs numbered, the s-m-n theorem, the halting problem, Rice's theorem and the recursion theorem.
- [Recursion and double recursion](https://doi.org/10.1090/S0002-9904-1948-09121-2) - Raphael M. Robinson, 1948, article (free), Bulletin of the American Mathematical Society. Simplifies the function of Péter to the form A(0, n) = n + 1, A(m + 1, 0) = A(m, 1), A(m + 1, n + 1) = A(m, A(m + 1, n)), which is the one most books now use.
- **Begründung der elementaren Arithmetik durch die rekurrierende Denkweise ohne Anwendung scheinbarer Veränderlichen mit unendlichem Ausdehnungsbereich** - Thoralf Skolem, 1923, article, Videnskapsselskapets Skrifter, I. Matematisk-naturvidenskabelig Klasse. In German. Builds the arithmetic of the natural numbers from definitions by recursion and proofs by induction, with no quantifiers over all numbers; the start of primitive recursive arithmetic. An English translation is in van Heijenoort's From Frege to Gödel (1967).
- [Zum Hilbertschen Aufbau der reellen Zahlen](https://doi.org/10.1007/BF01459088) - Wilhelm Ackermann, 1928, article, Mathematische Annalen. In German. Defines a function of three natural numbers by nested recursion, whose first cases are addition, multiplication and powers, and proves that it is not primitive recursive.
- [Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I](https://doi.org/10.1007/BF01700692) - Kurt Gödel, 1931, article, Monatshefte für Mathematik und Physik. In German. The paper of the incompleteness theorems. It codes formulas and proofs by numbers, defines the relation "x is a proof of y" in a list of definitions by recursion, and builds a sentence that says of itself that it is not provable.
- [Konstruktion nichtrekursiver Funktionen](https://doi.org/10.1007/BF01472200) - Rózsa Péter, 1935, article, Mathematische Annalen. In German. Builds functions of two arguments by nested recursion that are computable but not primitive recursive, by a diagonal argument and by bounds on growth; the function of two arguments now called the Ackermann-Péter function descends from this paper.
- [The complexity of loop programs](https://doi.org/10.1145/800196.806014) - Albert R. Meyer and Dennis M. Ritchie, 1967, paper, Proceedings of the 22nd National Conference of the ACM. Defines LOOP programs, proves that they compute exactly the primitive recursive functions, and sorts them by the depth of nested loops into a hierarchy, with a bound on the running time at each depth.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 4. Partial recursive functions and the Church-Turing thesis

[Read the chapter online](https://math3.tamnd.com/read/f5/partial-recursive/).

Key ideas: minimization, partial recursive function, total recursive function, Kleene's T predicate, Kleene normal form, Church-Turing thesis.

- **Introduction to Metamathematics** - S. C. Kleene, 1952, book, North-Holland. The standard text of recursive function theory for decades. It treats the partial recursive functions, the T predicate and the normal form, and introduces the names Church's thesis and Turing's thesis.
- [Computability: An Introduction to Recursive Function Theory](https://doi.org/10.1017/CBO9781139171496) - Nigel J. Cutland, 1980, book, Cambridge University Press. A textbook of computability built on the unlimited register machine of Shepherdson and Sturgis, with its programs numbered, the s-m-n theorem, the halting problem, Rice's theorem and the recursion theorem.
- [Computability of recursive functions](https://doi.org/10.1145/321160.321170) - John C. Shepherdson and Howard E. Sturgis, 1963, article (free), Journal of the ACM. The unlimited register machine, with registers that hold natural numbers and a short list of instructions, and a proof that it computes exactly the partial recursive functions. Its programs are built up from subroutines, as the macros of F5 Chapter 1.
- **Universality in elementary cellular automata** - Matthew Cook, 2004, article (free), Complex Systems. Proves that the elementary cellular automaton rule 110 can simulate any Turing machine, through cyclic tag systems.
- [An unsolvable problem of elementary number theory](https://doi.org/10.2307/2371045) - Alonzo Church, 1936, article, American Journal of Mathematics. Church's thesis, and the proof that no λ-definable function decides whether a λ-term has a normal form.
- [General recursive functions of natural numbers](https://doi.org/10.1007/BF01565439) - S. C. Kleene, 1936, article, Mathematische Annalen. Introduces the minimization operator into the definition of the recursive functions and proves the normal form theorem, that every general recursive function is obtained from primitive recursive functions by one minimization.
- [Finite combinatory processes: formulation 1](https://doi.org/10.2307/2269031) - Emil L. Post, 1936, article, The Journal of Symbolic Logic. A worker moves along a row of boxes, marks or erases a box and follows a finite list of directions; a model of computation found at the same time as Turing's and very close to it.
- [On computable numbers, with an application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230) - Alan M. Turing, 1937, article, Proceedings of the London Mathematical Society. Turing machines, and a second proof, independent of Church's, that validity in first-order logic is not decidable.
- [Recursive unsolvability of Post's problem of "Tag" and other topics in theory of Turing machines](https://doi.org/10.2307/1970290) - Marvin L. Minsky, 1961, article, Annals of Mathematics. Shows that a machine with two counters, each able to add 1, subtract 1 and test for 0, can simulate any Turing machine, and uses it to prove that Post's tag problem is unsolvable.
- [Church's thesis and principles for mechanisms](https://doi.org/10.1016/S0049-237X(08)71257-6) - Robin Gandy, 1980, chapter, The Kleene Symposium. States four principles for discrete deterministic machines that may act in parallel, among them a bound on the parts and local causation, and proves that a machine that satisfies them computes only Turing computable functions.
- [Computability and recursion](https://doi.org/10.2307/420992) - Robert I. Soare, 1996, article, Bulletin of Symbolic Logic. A history of the words recursive and computable, and a proposal to call the subject computability theory.
- **On undecidable propositions of formal mathematical systems** - Kurt Gödel, 1934, report, Institute for Advanced Study, Princeton. Lecture notes taken by S. C. Kleene and J. B. Rosser, reprinted in M. Davis (ed.), The Undecidable, 1965. Section 9 defines the general recursive functions by systems of equations, after a suggestion of Herbrand.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 5. The lambda calculus as a model of computation

[Read the chapter online](https://math3.tamnd.com/read/f5/lambda-calculus/).

Key ideas: λ-term, free variable of a λ-term, α-equivalence, β-reduction, redex, β-normal form, Church-Rosser theorem, Church numeral and 3 more.

- **The Calculi of Lambda-Conversion** - Alonzo Church, 1941, book, Princeton University Press. Church's own account of the λ-calculus as a calculus of conversion, with the λI-calculus, in which the variable of each λ must occur in its body, as the main system.
- **Combinatory Logic, Volume I** - Haskell B. Curry and Robert Feys, 1958, book, North-Holland. The treatise on combinatory logic and the λ-calculus. It gives the definition of substitution with renaming by cases that most later books use, and it states the standardization theorem.
- **The Lambda Calculus: Its Syntax and Semantics** - Henk P. Barendregt, 1984, book, North-Holland. The reference work on the untyped λ-calculus, with conversion, reduction, confluence, strategies, standardization, combinators and models.
- [Lambda-Calculus and Combinators: An Introduction](https://doi.org/10.1017/CBO9780511809835) - J. Roger Hindley and Jonathan P. Seldin, 2008, book, Cambridge University Press. A textbook of the λ-calculus and combinatory logic at the level of this chapter, with substitution, reduction, the Church-Rosser theorem and simple types.
- [Some properties of conversion](https://doi.org/10.1090/s0002-9947-1936-1501858-0) - Alonzo Church and J. Barkley Rosser, 1936, article (free), Transactions of the American Mathematical Society. The proof that conversion in the λ-calculus is confluent, so that a term has at most one normal form.
- [Parallel reductions in λ-calculus](https://doi.org/10.1006/inco.1995.1057) - Masako Takahashi, 1995, article (free), Information and Computation. Short proofs of the Church-Rosser theorem and of the standardization theorem with parallel reduction and the complete development M* of a term.
- [Über die Bausteine der mathematischen Logik](https://doi.org/10.1007/BF01448013) - Moses Schönfinkel, 1924, article, Mathematische Annalen. Introduces the combinators, among them the ones now called S and K, and shows that they remove bound variables from logic. Functions of several arguments become functions of one argument that return functions.
- [Grundlagen der kombinatorischen Logik](https://doi.org/10.2307/2370619) - H. B. Curry, 1930, article, American Journal of Mathematics. Curry's thesis, which builds combinatory logic as a formal system with S and K and proves its combinatory completeness.
- [A set of postulates for the foundation of logic](https://doi.org/10.2307/1968337) - Alonzo Church, 1932, article, Annals of Mathematics. The paper that introduced the notation λx.M for a function given by a rule, as part of a system of logic that later proved inconsistent.
- [The inconsistency of certain formal logics](https://doi.org/10.2307/1968646) - Stephen Cole Kleene and J. Barkley Rosser, 1935, article, Annals of Mathematics. The proof that the systems of logic of Church and of Curry, built on the untyped λ-calculus and on combinators, are inconsistent.
- [An unsolvable problem of elementary number theory](https://doi.org/10.2307/2371045) - Alonzo Church, 1936, article, American Journal of Mathematics. Church's thesis, and the proof that no λ-definable function decides whether a λ-term has a normal form.
- [λ-definability and recursiveness](https://doi.org/10.1215/S0012-7094-36-00227-2) - S. C. Kleene, 1936, article, Duke Mathematical Journal. The proof that the λ-definable functions of natural numbers are exactly the general recursive functions.
- [Computability and λ-definability](https://doi.org/10.2307/2268280) - Alan M. Turing, 1937, article, Journal of Symbolic Logic. The proof that the functions computed by Turing machines are exactly the λ-definable functions.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 6. Universal machines and the halting problem

[Read the chapter online](https://math3.tamnd.com/read/f5/halting-problem/).

Key ideas: index, padding lemma, universal function, universal Turing machine, s-m-n theorem, halting problem, halting set, dovetailing.

- **Introduction to Metamathematics** - S. C. Kleene, 1952, book, North-Holland. The standard text of recursive function theory for decades. It treats the partial recursive functions, the T predicate and the normal form, and introduces the names Church's thesis and Turing's thesis.
- [Computability: An Introduction to Recursive Function Theory](https://doi.org/10.1017/CBO9781139171496) - Nigel J. Cutland, 1980, book, Cambridge University Press. A textbook of computability built on the unlimited register machine of Shepherdson and Sturgis, with its programs numbered, the s-m-n theorem, the halting problem, Rice's theorem and the recursion theorem.
- [On non-computable functions](https://doi.org/10.1002/j.1538-7305.1962.tb00480.x) - Tibor Radó, 1962, article (free), The Bell System Technical Journal. Defines the busy beaver game, the largest number of 1s that a halting machine with n states leaves on a blank tape, and proves that this function and the largest number of steps grow faster than every computable function.
- [A note on the Entscheidungsproblem](https://doi.org/10.2307/2269326) - Alonzo Church, 1936, article, Journal of Symbolic Logic. The proof that no effective method decides whether a formula of first-order logic is valid.
- [On computable numbers, with an application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230) - Alan M. Turing, 1937, article, Proceedings of the London Mathematical Society. Turing machines, and a second proof, independent of Church's, that validity in first-order logic is not decidable.
- [On notation for ordinal numbers](https://doi.org/10.2307/2267778) - Stephen C. Kleene, 1938, article, The Journal of Symbolic Logic. Introduces notations for ordinals by indices of partial recursive functions, and with them the s-m-n theorem and the recursion theorem for indices.
- [The 3x + 1 problem and its generalizations](https://doi.org/10.1080/00029890.1985.11971528) - Jeffrey C. Lagarias, 1985, article, The American Mathematical Monthly. A survey of the Collatz problem, the map that halves an even number and sends an odd n to 3n + 1, with its history, the heuristic that trajectories shrink on average, and generalizations, among them Conway's proof that a related class of problems is undecidable.
- [Analyzing program termination and complexity automatically with AProVE](https://doi.org/10.1007/s10817-016-9388-y) - Jürgen Giesl, Cornelius Aschermann and others, 2017, article, Journal of Automated Reasoning. Describes AProVE, a tool that tries to prove or disprove the termination of programs in Java, C, Haskell and Prolog and of term rewrite systems, by translating them into rewrite systems or integer transition systems and searching for ranking functions.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 7. Reductions and Rice's theorem

[Read the chapter online](https://math3.tamnd.com/read/f5/reductions/).

Key ideas: many-one reduction, one-one reduction, index set, Rice's theorem, Post correspondence problem, Thue system, word problem for semigroups, Wang tile and 1 more.

- **Grundzüge der theoretischen Logik** - David Hilbert and Wilhelm Ackermann, 1928, book, Springer. In German. The first textbook of first-order logic. It asks whether validity is complete for derivations, and it calls the decision problem, a method that decides in finitely many steps whether a given formula is valid, the main problem of mathematical logic.
- [The undecidability of the domino problem](https://doi.org/10.1090/memo/0066) - Robert Berger, 1966, book, American Mathematical Society. Proves that no algorithm decides whether a set of Wang tiles tiles the plane, and gives the first set of tiles that tiles the plane only without a period.
- [Computability: An Introduction to Recursive Function Theory](https://doi.org/10.1017/CBO9781139171496) - Nigel J. Cutland, 1980, book, Cambridge University Press. A textbook of computability built on the unlimited register machine of Shepherdson and Sturgis, with its programs numbered, the s-m-n theorem, the halting problem, Rice's theorem and the recursion theorem.
- [A variant of a recursively unsolvable problem](https://doi.org/10.1090/S0002-9904-1946-08555-9) - Emil L. Post, 1946, article (free), Bulletin of the American Mathematical Society. Introduces the correspondence problem with dominoes and proves it unsolvable by a reduction from the word problem of normal systems.
- [Classes of recursively enumerable sets and their decision problems](https://doi.org/10.1090/S0002-9947-1953-0053041-6) - Henry Gordon Rice, 1953, article (free), Transactions of the American Mathematical Society. Proves that every nontrivial property of the computed function, or of the set a program lists, is undecidable.
- [A note on the Entscheidungsproblem](https://doi.org/10.2307/2269326) - Alonzo Church, 1936, article, Journal of Symbolic Logic. The proof that no effective method decides whether a formula of first-order logic is valid.
- [On computable numbers, with an application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230) - Alan M. Turing, 1937, article, Proceedings of the London Mathematical Society. Turing machines, and a second proof, independent of Church's, that validity in first-order logic is not decidable.
- **On the impossibility of certain algorithms in the theory of associative systems** - Andrey A. Markov, 1947, article, Doklady Akademii Nauk SSSR. In Russian. Proves, at the same time as Post and independently, that the word problem for semigroups is unsolvable.
- [Recursive unsolvability of a problem of Thue](https://doi.org/10.2307/2267170) - Emil L. Post, 1947, article, Journal of Symbolic Logic. Proves that the word problem for semigroups is unsolvable, by a Thue system built from a Turing machine. The argument that a shortest chain has no backward step is his.
- **On the algorithmic unsolvability of the word problem in group theory** - Pyotr S. Novikov, 1955, article, Trudy Matematicheskogo Instituta imeni V. A. Steklova. In Russian. The first proof that some finitely presented group has an unsolvable word problem.
- [The word problem](https://doi.org/10.2307/1970103) - William W. Boone, 1959, article, Annals of Mathematics. Gives a finitely presented group whose word problem has no algorithm. Novikov proved the same result independently in 1955.
- [Proving theorems by pattern recognition II](https://doi.org/10.1002/j.1538-7305.1961.tb03975.x) - Hao Wang, 1961, article, Bell System Technical Journal. Introduces the coloured square tiles, now called Wang tiles, to study a decidable fragment of first-order logic, and asks whether tiling the plane is decidable.
- **Enumerable sets are Diophantine** - Yuri Matiyasevich, 1970, article, Soviet Mathematics Doklady. Completes the proof that every listable set is Diophantine, so Hilbert's tenth problem has no algorithmic solution.
- [Unsolvability in 3 x 3 matrices](https://doi.org/10.1002/sapm1970491105) - Michael S. Paterson, 1970, article, Studies in Applied Mathematics. Proves that the mortality of finite sets of 3 by 3 integer matrices is undecidable, by a reduction from the Post correspondence problem.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 8. Computably enumerable sets and the recursion theorem

[Read the chapter online](https://math3.tamnd.com/read/f5/computably-enumerable/).

Key ideas: computably enumerable set, co-c.e. set, Rice-Shapiro theorem, Kleene's recursion theorem, quine, recursively inseparable.

- **Introduction to Metamathematics** - S. C. Kleene, 1952, book, North-Holland. The standard text of recursive function theory for decades. It treats the partial recursive functions, the T predicate and the normal form, and introduces the names Church's thesis and Turing's thesis.
- **Theory of Recursive Functions and Effective Computability** - Hartley Rogers, Jr., 1967, book, McGraw-Hill. The standard text of classical recursion theory, written with informal algorithms; it treats index sets, the recursion theorem and recursively inseparable sets.
- **Gödel, Escher, Bach: an Eternal Golden Braid** - Douglas R. Hofstadter, 1979, book, Basic Books. A book about formal systems, self-reference and minds. Its first chapter poses the MIU puzzle, and a later chapter solves it with the count of the letters I modulo 3.
- [Computability: An Introduction to Recursive Function Theory](https://doi.org/10.1017/CBO9781139171496) - Nigel J. Cutland, 1980, book, Cambridge University Press. A textbook of computability built on the unlimited register machine of Shepherdson and Sturgis, with its programs numbered, the s-m-n theorem, the halting problem, Rice's theorem and the recursion theorem.
- [Recursively enumerable sets of positive integers and their decision problems](https://doi.org/10.1090/S0002-9904-1944-08111-1) - Emil L. Post, 1944, article (free), Bulletin of the American Mathematical Society. Makes the recursively enumerable sets the object of study, proves that a set is recursive when it and its complement are recursively enumerable, and builds simple sets.
- [Classes of recursively enumerable sets and their decision problems](https://doi.org/10.1090/S0002-9947-1953-0053041-6) - Henry Gordon Rice, 1953, article (free), Transactions of the American Mathematical Society. Proves that every nontrivial property of the computed function, or of the set a program lists, is undecidable.
- [Degrees of computability](https://doi.org/10.1090/S0002-9947-1956-0085187-1) - Norman Shapiro, 1956, article (free), Transactions of the American Mathematical Society. Studies the degrees of sets of indices, and proves with them the Rice-Shapiro theorem on the classes of functions whose indices can be listed.
- [Reflections on trusting trust](https://doi.org/10.1145/358198.358210) - Ken Thompson, 1984, article (free), Communications of the ACM. The Turing Award lecture that starts from a self-printing program and builds a compiler that hides a back door in its own binary, with a clean source.
- [On notation for ordinal numbers](https://doi.org/10.2307/2267778) - Stephen C. Kleene, 1938, article, The Journal of Symbolic Logic. Introduces notations for ordinals by indices of partial recursive functions, and with them the s-m-n theorem and the recursion theorem for indices.
- [On completely recursively enumerable classes and their key arrays](https://doi.org/10.2307/2269105) - Henry Gordon Rice, 1956, article, The Journal of Symbolic Logic. Shows that a class of recursively enumerable sets whose indices can be listed is determined by finite sets, one half of the Rice-Shapiro theorem.
- [Computability and recursion](https://doi.org/10.2307/420992) - Robert I. Soare, 1996, article, Bulletin of Symbolic Logic. A history of the words recursive and computable, and a proposal to call the subject computability theory.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 9. Gödel's incompleteness theorems

[Read the chapter online](https://math3.tamnd.com/read/f5/incompleteness-theorems/).

Key ideas: Sigma_1 formula, Sigma_1-completeness, undecidable theory, essentially undecidable, Löb's theorem, Tennenbaum's theorem.

- **Grundlagen der Mathematik II** - David Hilbert and Paul Bernays, 1939, book, Springer. The second volume of the foundations of mathematics. It gives the first full proof of Gödel's second incompleteness theorem, from conditions on the provability predicate.
- [A Decision Method for Elementary Algebra and Geometry](https://doi.org/10.1525/9780520348097) - Alfred Tarski, 1951, book, University of California Press. Second edition of a RAND report of 1948. Gives a procedure that decides every statement of elementary algebra and geometry over the real numbers.
- **Introduction to Metamathematics** - S. C. Kleene, 1952, book, North-Holland. The standard text of recursive function theory for decades. It treats the partial recursive functions, the T predicate and the normal form, and introduces the names Church's thesis and Turing's thesis.
- **Undecidable Theories** - Alfred Tarski, Andrzej Mostowski and others, 1953, book, North-Holland. Introduces essentially undecidable theories and the finite theory now called Robinson arithmetic, and carries undecidability through interpretations to rings, fields and groups.
- [Models of Peano Arithmetic](https://doi.org/10.1093/oso/9780198532132.001.0001) - Richard Kaye, 1991, book, Oxford University Press. A course on the models of first-order Peano arithmetic. It treats the order type of countable nonstandard models, overspill, the arithmetized completeness theorem, Tennenbaum's theorem and the independence results of Paris and Harrington.
- [An Introduction to Gödel's Theorems](https://doi.org/10.1017/CBO9781139149105) - Peter Smith, 2013, book, Cambridge University Press. A textbook on the incompleteness theorems. It proves them in detail for Robinson arithmetic and Peano arithmetic, with the primitive recursive functions, the diagonal lemma, Rosser's theorem and the derivability conditions.
- [Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I](https://doi.org/10.1007/BF01700692) - Kurt Gödel, 1931, article, Monatshefte für Mathematik und Physik. In German. The paper of the incompleteness theorems. It codes formulas and proofs by numbers, defines the relation "x is a proof of y" in a list of definitions by recursion, and builds a sentence that says of itself that it is not provable.
- [Extensions of some theorems of Gödel and Church](https://doi.org/10.2307/2269028) - J. Barkley Rosser, 1936, article, Journal of Symbolic Logic. Replaces the assumption of omega-consistency in Gödel's first incompleteness theorem by consistency, with a sentence that compares the lengths of proofs.
- [Definability and decision problems in arithmetic](https://doi.org/10.2307/2266510) - Julia Robinson, 1949, article, Journal of Symbolic Logic. Defines the integers in the field of rational numbers by a formula on quadratic forms, so the theory of the rationals is undecidable.
- [Solution of a problem of Leon Henkin](https://doi.org/10.2307/2266895) - M. H. Löb, 1955, article, Journal of Symbolic Logic. Proves that a sentence which says of itself that it is provable is provable, from derivability conditions that simplify those of Hilbert and Bernays.
- **Non-archimedean models for arithmetic** - Stanley Tennenbaum, 1959, article, Notices of the American Mathematical Society. A conference abstract. It states that no nonstandard model of Peano arithmetic has a computable addition or a computable multiplication.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 10. The arithmetical hierarchy

[Read the chapter online](https://math3.tamnd.com/read/f5/arithmetical-hierarchy/).

Key ideas: arithmetical hierarchy, Sigma_n relation, arithmetical set, Gamma-complete set, oracle machine, Turing reducible, use principle, Turing jump and 1 more.

- **Theory of Recursive Functions and Effective Computability** - Hartley Rogers, Jr., 1967, book, McGraw-Hill. The standard text of classical recursion theory, written with informal algorithms; it treats index sets, the recursion theorem and recursively inseparable sets.
- [Turing Computability: Theory and Applications](https://doi.org/10.1007/978-3-642-31933-4) - Robert I. Soare, 2016, book, Springer. A modern text on computability with oracle machines, the jump, the arithmetical hierarchy, the limit lemma, the index sets and the priority method.
- [Recursive predicates and quantifiers](https://doi.org/10.1090/S0002-9947-1943-0007371-8) - S. C. Kleene, 1943, article (free), Transactions of the American Mathematical Society. Classifies predicates by the prefix of quantifiers in front of a recursive predicate, proves the normal form with the T predicate, and shows by enumeration and diagonalization that each level is larger than the one below.
- [On definable sets of positive integers](https://doi.org/10.4064/fm-34-1-81-112) - Andrzej Mostowski, 1947, article (free), Fundamenta Mathematicae. Finds the classification of arithmetically definable sets by quantifier prefixes independently of Kleene, and relates it to the projective hierarchy of descriptive set theory.
- **Degrees of recursive unsolvability: preliminary report** - Emil L. Post, 1948, article (free), Bulletin of the American Mathematical Society. An abstract that defines the degrees of unsolvability, the jump of a set, and states the connection between the jumps of the empty set and Kleene's quantifier classes.
- [Hierarchies of number-theoretic predicates](https://doi.org/10.1090/S0002-9904-1955-09896-3) - S. C. Kleene, 1955, article (free), Bulletin of the American Mathematical Society. Surveys the arithmetical, hyperarithmetical and analytical hierarchies, and the theorem that the hyperarithmetical predicates are the predicates in both the first existential and the first universal class of function quantifiers.
- [On notation for ordinal numbers](https://doi.org/10.2307/2267778) - Stephen C. Kleene, 1938, article, The Journal of Symbolic Logic. Introduces notations for ordinals by indices of partial recursive functions, and with them the s-m-n theorem and the recursion theorem for indices.
- [Systems of logic based on ordinals](https://doi.org/10.1112/plms/s2-45.1.161) - A. M. Turing, 1939, article, Proceedings of the London Mathematical Society. Introduces the oracle machine, a machine that may ask an oracle whether a number has a property, and iterates consistency statements along ordinal notations.
- [On degrees of unsolvability](https://doi.org/10.2307/1970028) - J. R. Shoenfield, 1959, article, Annals of Mathematics. Proves that the sets computable in the jump of a set are the limits of functions computable in the set, and uses it to study the degrees below the halting problem.
- [Limiting recursion](https://doi.org/10.2307/2270580) - E. Mark Gold, 1965, article, The Journal of Symbolic Logic. Studies the functions that are limits of computable sequences of guesses, counts the changes of mind, and relates the classes to the hierarchy of Kleene and Mostowski.
- [Trial and error predicates and the solution to a problem of Mostowski](https://doi.org/10.2307/2270581) - Hilary Putnam, 1965, article, The Journal of Symbolic Logic. Defines the trial and error predicates, decided by a procedure that may change its answer finitely often, and shows that they are the predicates computable in the halting set.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 11. Degrees and the priority method of Friedberg and Muchnik

[Read the chapter online](https://math3.tamnd.com/read/f5/turing-degrees/).

Key ideas: m-degree, productive, creative, simple, Turing degree, priority method, finite injury.

- **Theory of Recursive Functions and Effective Computability** - Hartley Rogers, Jr., 1967, book, McGraw-Hill. The standard text of classical recursion theory, written with informal algorithms; it treats index sets, the recursion theorem and recursively inseparable sets.
- **Recursively Enumerable Sets and Degrees** - Robert I. Soare, 1987, book, Springer. The standard text on the c.e. degrees, from Post's problem through finite and infinite injury to the density theorem.
- **Classical Recursion Theory** - Piergiorgio Odifreddi, 1989, book, North-Holland. A long survey of classical recursion theory, with the reducibilities between many-one and Turing reducibility.
- [Turing Computability: Theory and Applications](https://doi.org/10.1007/978-3-642-31933-4) - Robert I. Soare, 2016, book, Springer. A modern text on computability with oracle machines, the jump, the arithmetical hierarchy, the limit lemma, the index sets and the priority method.
- [Recursively enumerable sets of positive integers and their decision problems](https://doi.org/10.1090/S0002-9904-1944-08111-1) - Emil L. Post, 1944, article (free), Bulletin of the American Mathematical Society. Makes the recursively enumerable sets the object of study, proves that a set is recursive when it and its complement are recursively enumerable, and builds simple sets.
- [Two recursively enumerable sets of incomparable degrees of unsolvability (solution of Post's problem, 1944)](https://doi.org/10.1073/pnas.43.2.236) - Richard M. Friedberg, 1957, article (free), Proceedings of the National Academy of Sciences of the USA. Answers Post's problem with the first priority construction.
- [The upper semi-lattice of degrees of recursive unsolvability](https://doi.org/10.2307/1969708) - Stephen C. Kleene and Emil L. Post, 1954, article, Annals of Mathematics. Studies the Turing degrees as an upper semi-lattice and builds incomparable degrees below the degree of the halting problem by finite extensions.
- [Creative sets](https://doi.org/10.1002/malq.19550010205) - John Myhill, 1955, article, Zeitschrift für mathematische Logik und Grundlagen der Mathematik. Proves that creative sets are one-one complete and that one-one equivalent sets are recursively isomorphic.
- **On the unsolvability of the problem of reducibility in the theory of algorithms** - Albert A. Muchnik, 1956, article, Doklady Akademii Nauk SSSR. In Russian. Answers Post's problem independently of Friedberg, by a priority construction.
- [On the degrees less than 0'](https://doi.org/10.2307/1970214) - Gerald E. Sacks, 1963, article, Annals of Mathematics. Proves the splitting theorem for the recursively enumerable degrees.
- [The recursively enumerable degrees are dense](https://doi.org/10.2307/1970393) - Gerald E. Sacks, 1964, article, Annals of Mathematics. Proves the density theorem with an infinite-injury priority construction.
- [Lower bounds for pairs of recursively enumerable degrees](https://doi.org/10.1112/plms/s3-16.1.537) - Alistair H. Lachlan, 1966, article, Proceedings of the London Mathematical Society. Builds a minimal pair of recursively enumerable degrees, independently of Yates.
- [A minimal pair of recursively enumerable degrees](https://doi.org/10.2307/2269807) - C. E. Mike Yates, 1966, article, Journal of Symbolic Logic. Builds a minimal pair of recursively enumerable degrees, independently of Lachlan.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 12. Kolmogorov complexity

[Read the chapter online](https://math3.tamnd.com/read/f5/kolmogorov-complexity/).

Key ideas: Kolmogorov complexity, invariance theorem, incompressible string, prefix-free machine, prefix-free complexity, Chaitin's Omega.

- [An Introduction to Kolmogorov Complexity and Its Applications](https://doi.org/10.1007/978-3-030-11298-1) - Ming Li and Paul Vitányi, 2019, book, Springer. The standard reference on Kolmogorov complexity, with plain and prefix-free complexity, randomness of strings and sequences, the halting probability, and the incompressibility method for lower bounds.
- [A formal theory of inductive inference. Part I](https://doi.org/10.1016/S0019-9958(64)90223-2) - Ray J. Solomonoff, 1964, article (free), Information and Control. Assigns to a string the probability that a universal machine prints it from a random program, and proves that the choice of the machine matters only up to a constant factor, the first form of the invariance theorem.
- [One-tape, off-line Turing machine computations](https://doi.org/10.1016/S0019-9958(65)90399-2) - F. C. Hennie, 1965, article (free), Information and Control. Bounds the time of one-tape Turing machines from below by crossing sequences, and shows that a one-tape machine for the palindromes needs a number of steps of the order of the square of the length.
- [The definition of random sequences](https://doi.org/10.1016/S0019-9958(66)80018-9) - Per Martin-Löf, 1966, article (free), Information and Control. Defines a random infinite binary sequence as one that passes every effective statistical test, by a universal test built from c.e. sequences of open sets of small measure.
- [Mathematical logic as based on the theory of types](https://doi.org/10.2307/2369948) - Bertrand Russell, 1908, article, American Journal of Mathematics. The theory of types, made to avoid the paradox of the set of all sets that are not members of themselves.
- **Three approaches to the quantitative definition of information** - Andrei N. Kolmogorov, 1965, article, Problems of Information Transmission. Compares the combinatorial, the probabilistic and the algorithmic definitions of the amount of information in an object, defines the complexity of a string as the length of its shortest description, and proves the invariance theorem.
- [On the length of programs for computing finite binary sequences](https://doi.org/10.1145/321356.321363) - Gregory J. Chaitin, 1966, article, Journal of the ACM. Defines the complexity of a binary string by the length of the shortest program of a Turing machine that prints it, and studies the strings of maximal complexity.
- [Information-theoretic limitations of formal systems](https://doi.org/10.1145/321832.321839) - Gregory J. Chaitin, 1974, article, Journal of the ACM. Proves that a consistent formal system with c.e. axioms proves a lower bound on the complexity of a string only below a constant that depends on the system.
- **Laws of information conservation (nongrowth) and aspects of the foundation of probability theory** - Leonid A. Levin, 1974, article, Problems of Information Transmission. Introduces, independently of Chaitin, the complexity of strings with respect to machines with a prefix-free set of programs, and proves that algorithmic information does not grow under computable maps.
- [A theory of program size formally identical to information theory](https://doi.org/10.1145/321892.321894) - Gregory J. Chaitin, 1975, article, Journal of the ACM. Introduces the complexity of programs from a prefix-free set, the halting probability of a universal machine of this kind, and proves that its binary digits form a random sequence.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 13. Hilbert's tenth problem

[Read the chapter online](https://math3.tamnd.com/read/f5/hilberts-tenth-problem/).

Key ideas: Diophantine set, MRDP theorem, universal Diophantine equation, Pell sequence, exponential Diophantine relation.

- **Hilbert's Tenth Problem** - Yuri Matiyasevich, 1993, book, MIT Press. The book on the problem by the author of its solution, with the proof by Fibonacci numbers, the register machine proof, universal equations and many applications.
- [Mathematical problems](https://www.ams.org/journals/bull/1902-08-10/S0002-9904-1902-00923-3/) - David Hilbert, 1902, article (free), Bulletin of the American Mathematical Society. [doi](https://doi.org/10.1090/S0002-9904-1902-00923-3). The English translation by Mary Winston Newson of the lecture of 1900 in Paris, Mathematische Probleme, with Hilbert's 23 problems. The seventh problem asks whether a power such as 2 to the power of the square root of 2 is transcendental.
- [Existential definability in arithmetic](https://doi.org/10.1090/S0002-9947-1952-0048374-2) - Julia Robinson, 1952, article (free), Transactions of the American Mathematical Society. Shows that exponentiation is existentially definable from any Diophantine relation of roughly exponential growth, the hypothesis that Matiyasevich later verified.
- [Hilbert's tenth problem via additive combinatorics](https://arxiv.org/abs/2412.01768) - Peter Koymans and Carlo Pagano, 2024, article (free), arXiv preprint 2412.01768. Proves with elliptic curves and additive combinatorics that Hilbert's tenth problem has a negative answer over every infinite ring finitely generated over the integers, among them the rings of integers of all number fields.
- **Theorie des fonctions numeriques simplement periodiques** - Edouard Lucas, 1878, article, American Journal of Mathematics. A long memoir in French on the sequences of Fibonacci and Lucas and their divisibility. It contains the rule that gives a binomial coefficient modulo a prime from the base p digits of its two arguments.
- [Definability and decision problems in arithmetic](https://doi.org/10.2307/2266510) - Julia Robinson, 1949, article, Journal of Symbolic Logic. Defines the integers in the field of rational numbers by a formula on quadratic forms, so the theory of the rationals is undecidable.
- [Arithmetical problems and recursively enumerable predicates](https://doi.org/10.2307/2266325) - Martin Davis, 1953, article, Journal of Symbolic Logic. Shows that every recursively enumerable set has a normal form with existential quantifiers and one bounded universal quantifier in front of a polynomial equation, and conjectures that the bounded quantifier can be removed.
- [An unsolvable problem in number theory](https://doi.org/10.2307/2964679) - Hilary Putnam, 1960, article, Journal of Symbolic Logic. Observes that a Diophantine set of positive integers is the set of the positive values of a polynomial, the trick behind the polynomials for the primes.
- [The decision problem for exponential Diophantine equations](https://doi.org/10.2307/1970289) - Martin Davis, Hilary Putnam and others, 1961, article, Annals of Mathematics. Proves that every recursively enumerable set is exponential Diophantine, by removing the bounded universal quantifier of the normal form with the Chinese remainder theorem.
- **Enumerable sets are Diophantine** - Yuri Matiyasevich, 1970, article, Soviet Mathematics Doklady. Completes the proof that every listable set is Diophantine, so Hilbert's tenth problem has no algorithmic solution.
- [Hilbert's tenth problem is unsolvable](https://doi.org/10.1080/00029890.1973.11993265) - Martin Davis, 1973, article, American Mathematical Monthly. A complete exposition of the negative solution, with Pell equations in place of Fibonacci numbers, the step-down lemma and the bounded quantifier theorem. Its proof is the one formalized in Mathlib.
- [Diophantine representation of the set of prime numbers](https://doi.org/10.1080/00029890.1976.11994142) - James P. Jones, Daihachiro Sato and others, 1976, article, American Mathematical Monthly. Writes down a polynomial of degree 25 in 26 variables whose positive values are exactly the primes, as a product of k + 2 and one minus a sum of 14 squares.
- [Universal Diophantine equation](https://doi.org/10.2307/2273588) - James P. Jones, 1982, article, Journal of Symbolic Logic. Gives explicit universal Diophantine equations and the trade-off between the number of unknowns and the degree, among them 9 unknowns, and degree 4 with 58 unknowns.
- [Register machine proof of the theorem on exponential Diophantine representation of enumerable sets](https://doi.org/10.2307/2274135) - James P. Jones and Yuri Matiyasevich, 1984, article, Journal of Symbolic Logic. Writes the run of a register machine as conditions on the base 2 digits of a few numbers, with masking by binomial coefficients, which gives a short proof that every enumerable set is exponential Diophantine.
- [Hilbert's tenth problem over the rational numbers](https://github.com/openai/math/blob/main/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026/main.pdf) - OpenAI, 2026, report (free), OpenAI. Claims that no algorithm decides whether a polynomial with integer coefficients has a rational zero. Not refereed.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### 14. Time: the bridge to P, NP and the theorem of Cook and Levin

[Read the chapter online](https://math3.tamnd.com/read/f5/time/).

Key ideas: time complexity, Cobham-Edmonds thesis, bounded halting problem.

- [Computational Complexity: A Modern Approach](https://doi.org/10.1017/CBO9780511804090) - Sanjeev Arora and Boaz Barak, 2009, book, Cambridge University Press. A graduate textbook on complexity theory. Chapter 1 counts the steps of Turing machines and of their simulations, Chapter 2 proves the Cook-Levin theorem, and Chapter 3 proves the hierarchy theorems and the theorem of Baker, Gill and Solovay.
- **Introduction to the Theory of Computation** - Michael Sipser, 2013, book, Cengage Learning. A textbook on automata, computability and complexity. Chapter 7 defines the classes P and NP with Turing machines, proves the Cook-Levin theorem by a tableau, and Chapter 9 proves the time hierarchy theorem and discusses relativization.
- [On the computational complexity of algorithms](https://doi.org/10.1090/S0002-9947-1965-0170805-7) - Juris Hartmanis and Richard E. Stearns, 1965, article (free), Transactions of the American Mathematical Society. Measures the cost of a computation by the number of steps of a Turing machine as a function of the input size, and proves that more time allows more problems to be solved.
- **The intrinsic computational difficulty of functions** - Alan Cobham, 1965, paper, Logic, Methodology and Philosophy of Science: Proceedings of the 1964 International Congress. Proposes the class of functions computable in time polynomial in the length of the input as a natural class, independent of the model of computation.
- [Paths, trees, and flowers](https://doi.org/10.4153/CJM-1965-045-4) - Jack Edmonds, 1965, article, Canadian Journal of Mathematics. Gives the first polynomial algorithm for maximum matchings in all graphs, by shrinking odd cycles called blossoms, and argues that an algorithm is good when its time is bounded by a polynomial.
- [The complexity of theorem-proving procedures](https://doi.org/10.1145/800157.805047) - Stephen A. Cook, 1971, paper, Proceedings of the Third Annual ACM Symposium on Theory of Computing. Proves that the satisfiability of propositional formulas is as hard as every problem that a nondeterministic machine solves in polynomial time, the start of the theory of NP-completeness.
- [Reducibility among combinatorial problems](https://doi.org/10.1007/978-1-4684-2001-2_9) - Richard M. Karp, 1972, paper, Complexity of Computer Computations. Shows that 21 combinatorial problems, among them the chromatic number, the Hamiltonian cycle and the clique, are NP-complete, by reductions from satisfiability.
- **Universal sequential search problems** - Leonid A. Levin, 1973, article, Problems of Information Transmission. The English translation of a short Russian paper that defines universal search problems, the analogue of NP-complete problems, and shows that several natural problems are universal. Found independently of Cook.
- **Super-exponential complexity of Presburger arithmetic** - Michael J. Fischer and Michael O. Rabin, 1974, paper, Complexity of Computation. Proves that every decision procedure for Presburger arithmetic, even a nondeterministic one, takes more than doubly exponential time on some sentences of each large length, and a singly exponential lower bound for the theory of the real numbers with addition.
- [Relativizations of the P =? NP question](https://doi.org/10.1137/0204037) - Theodore Baker, John Gill and others, 1975, article, SIAM Journal on Computing. Constructs an oracle relative to which P equals NP and another relative to which they differ, so that arguments which hold relative to every oracle cannot settle the question.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## People

The people whose works this volume cites most, and the people chosen for it.

- **Stephen Cole Kleene** - Volumes: [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md), [D2](../volumes/D2-combinatorics.md). Cited works: 9.
- **Emil L. Post** - Volumes: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md). Cited works: 7.
- **Alonzo Church** - Volumes: [F2](../volumes/F2-logic.md), [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Cited works: 6.
- **Alan M. Turing** - Volumes: [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md), [D12](../volumes/D12-algorithms.md), [C1](../volumes/C1-numerical-analysis.md), [C3](../volumes/C3-numerical-linear-algebra.md). Cited works: 4.
- **David Hilbert** - Volumes: [S12](../volumes/S12-geometry-and-transformations.md), [S16](../volumes/S16-euclidean-geometry.md), [S18](../volumes/S18-exponentials-and-logarithms.md), [F5](../volumes/F5-computability.md), [A1](../volumes/A1-linear-algebra.md), [A4](../volumes/A4-rings.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md) and 20 more. Cited works: 19.
- **Gregory J. Chaitin** - Volumes: [F5](../volumes/F5-computability.md). Cited works: 3.
- **Hilary Putnam** - Volumes: [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [D12](../volumes/D12-algorithms.md). Cited works: 4.
- **J. Barkley Rosser** - Volumes: [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Cited works: 3.
- **James P. Jones** - Volumes: [F5](../volumes/F5-computability.md). Cited works: 3.
- **Julia Robinson** - Volumes: [F5](../volumes/F5-computability.md). Cited works: 3.
- **Martin Davis** - Volumes: [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [D12](../volumes/D12-algorithms.md). Cited works: 5.
- **Robert I. Soare** - Volumes: [F5](../volumes/F5-computability.md). Cited works: 3.

## Recent results

Papers, preprints and reports from 2020 on. A work marked not refereed has not yet passed review by a journal.

- [Determination of the fifth Busy Beaver value](https://arxiv.org/abs/2509.12337) - The bbchallenge Collaboration, 2026, paper (free), Proceedings of the 58th Annual ACM Symposium on Theory of Computing (STOC). [doi](https://doi.org/10.1145/3798129.3806376). Proves that the largest number of steps of a halting machine with five states and two symbols is 47 176 870, by deciding the halting of each of 181 385 789 machines, with a proof checked by the Coq proof assistant.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, software (free). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Hilbert's tenth problem over the rational numbers](https://github.com/openai/math/blob/main/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026/main.pdf) - OpenAI, 2026, report (free), OpenAI. Claims that no algorithm decides whether a polynomial with integer coefficients has a rational zero. Not refereed.
- [Hilbert's tenth problem via additive combinatorics](https://arxiv.org/abs/2412.01768) - Peter Koymans and Carlo Pagano, 2024, article (free), arXiv preprint 2412.01768. Proves with elliptic curves and additive combinatorics that Hilbert's tenth problem has a negative answer over every infinite ring finitely generated over the integers, among them the rings of integers of all number fields.

## Formal mathematics

Where the subject stands in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), the library of formal mathematics in Lean, as the plan of the volume says:

`Mathlib/Computability` (`TuringMachine`, `Primrec`, `Partrec.lean`, `PartrecCode.lean`, `Halting.lean` with `ComputablePred.rice`, `Ackermann.lean`, `RE.lean`, `Reduce.lean`, `TuringDegree.lean`), `Mathlib/Logic/Godel/GodelBetaFunction.lean`, `Mathlib/NumberTheory/Dioph.lean` and `Mathlib/NumberTheory/PellMatiyasevic.lean` (exponentiation is Diophantine). The incompleteness theorems and the full MRDP theorem are new work in math3-lean.

---

Generated from [math3-handbook](https://github.com/tamnd/math3-handbook) at commit `c2c6ba9`, 27 December 2026, release v0.1.59. Do not edit by hand: change `data/` or `tools/awesome.py` and run the build.
