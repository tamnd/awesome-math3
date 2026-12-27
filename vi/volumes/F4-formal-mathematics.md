# F4 Toán học hình thức

Trang này bằng tiếng Anh: [English](../../volumes/F4-formal-mathematics.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F4

Đại học, năm 2. Trạng thái: đã phát hành. Độ dài: 367 trang.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/f4/) - Tập sách trên trang web, theo từng chương.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/F4-formal-mathematics-vi.pdf) - Bản tiếng Việt của tập sách trong một tệp PDF, từ bản phát hành mới nhất.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/F4-formal-mathematics-vi.epub) - Bản tiếng Việt của tập sách dưới dạng sách điện tử, từ bản phát hành mới nhất.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/F4-formal-mathematics.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/F4-formal-mathematics.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [F1 Chứng minh](../volumes/F1-proofs.md), [A1 Đại số tuyến tính](../volumes/A1-linear-algebra.md).

Đọc tiếp: [F7 Lý thuyết kiểu](../volumes/F7-type-theory.md).

## Vì sao nên đọc

Every theorem of Math 3.0 has a Lean twin, and this volume makes you able to read, change and write them. You learn to state mathematics so that a machine checks it, to find what Mathlib already knows, and to take part in a formal project.

**Cột mốc.** A chapter of A1 formalized end to end by the reader, from the definitions to the rank-nullity theorem, in the style of math3-lean.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- **Intuitionistic Type Theory** - Per Martin-Löf, 1984, sách, Bibliopolis. Notes by Giovanni Sambin of lectures given in Padua in June 1980. The type theory with dependent function types, dependent pairs and identity types, in which a proposition is the type of its proofs.
- [Linear Algebra Done Right](https://linear.axler.net/) - Sheldon Axler, 2024, sách (miễn phí), Springer. [doi](https://doi.org/10.1007/978-3-031-41026-0). Free PDF from the author's site under CC BY-NC.
- [Edinburgh LCF: A Mechanised Logic of Computation](https://doi.org/10.1007/3-540-09724-4) - Michael J. Gordon, Robin Milner và cs., 1979, sách, Springer. The system LCF and its language ML. Theorems form an abstract type that only the rules of inference can make, and tactics and tacticals build proofs backwards from a goal.
- **Foundations of Constructive Analysis** - Errett Bishop, 1967, sách, McGraw-Hill. Analysis without the law of the excluded middle. It defines a set by the rule that constructs its members together with the relation of equality between them, the idea behind setoids in type theory.
- [Finite-Dimensional Vector Spaces](https://doi.org/10.1007/978-1-4612-6387-6) - Paul R. Halmos, 1958, sách, Van Nostrand. The book that made the abstract finite-dimensional vector space the standard course; Sections 5 to 8 treat independence, bases and dimension. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics.

## Các chương

### Chương 1. Lean 4, trình soạn thảo và khung infoview

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f4/lean-and-the-editor/).

Khái niệm chính: trợ lý chứng minh, khung infoview, mục tiêu, chỗ trống sorry.

- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, bài báo (miễn phí), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura và Sebastian Ullrich, 2021, chương sách (miễn phí), Automated Deduction, CADE 28. The design of Lean 4.
- [The mathematical language AUTOMATH, its usage, and some of its extensions](https://doi.org/10.1007/BFb0060623) - N. G. de Bruijn, 1970, chương sách, Symposium on Automatic Demonstration. The first description in print of Automath, the language for mathematics that de Bruijn started in Eindhoven in 1967, in which a computer checks each line of a proof.
- **Checking Landau's "Grundlagen" in the AUTOMATH system** - L. S. van Benthem Jutting, 1977, luận án, Technische Hogeschool Eindhoven. The doctoral thesis that put all of Landau's book on the number systems, from the natural numbers to the complex numbers, into Automath and had it checked by the computer. Parts of it are reprinted in the collection Selected Papers on Automath (North-Holland, 1994).
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) - Jeremy Avigad và Patrick Massot, 2020, trang web (miễn phí), leanprover-community. A tutorial on proofs in Lean with Mathlib, from calculations and logic to sets, functions, structures, linear algebra and analysis. First written for Lean 3 in 2020 and moved to Lean 4 since; it comes with a project to download and work in.
- [Natural Number Game](https://adam.math.hhu.de/#/g/leanprover-community/nng4) - Kevin Buzzard và Mohammad Pedramfar, 2023, trang web (miễn phí), Lean Game Server, Heinrich Heine University Düsseldorf. A game in the browser that builds the natural numbers in Lean 4 from zero and successor, and proves the rules of addition, multiplication and order with a few tactics.
- [The Mechanics of Proof](https://hrmacbeth.github.io/math2001/) - Heather Macbeth, 2023, bài giảng (miễn phí). A first course in proofs with each proof written in Lean 4 and Mathlib, next to the proof in words.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura và cs., 2024, trang web (miễn phí), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.
- [Lean community website](https://leanprover-community.github.io/) - The Lean community, 2026, trang web (miễn phí), leanprover-community. The pages on how to install Lean and Mathlib, how to meet the community on the Zulip chat (with the channel "new members"), and how to make a minimal working example (mwe.html).
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 2. Hạng thức, kiểu và mệnh đề

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f4/terms-and-types/).

Khái niệm chính: hạng thức có kiểu, kiểu hàm, trừu tượng hóa lambda, kiểu hàm phụ thuộc, lý thuyết kiểu phụ thuộc, vũ trụ kiểu, kiểu của các mệnh đề, mệnh đề là kiểu và 6 khái niệm khác.

- **Intuitionistic Type Theory** - Per Martin-Löf, 1984, sách, Bibliopolis. Notes by Giovanni Sambin of lectures given in Padua in June 1980. The type theory with dependent function types, dependent pairs and identity types, in which a proposition is the type of its proofs.
- [Functionality in combinatory logic](https://doi.org/10.1073/pnas.20.11.584) - H. B. Curry, 1934, bài báo (miễn phí), Proceedings of the National Academy of Sciences. Gives each combinator a type, and sees that the types of the basic combinators are the axioms of implicational logic. This is the first form of propositions as types.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura và Sebastian Ullrich, 2021, chương sách (miễn phí), Automated Deduction, CADE 28. The design of Lean 4.
- [Mathematical logic as based on the theory of types](https://doi.org/10.2307/2369948) - Bertrand Russell, 1908, bài báo, American Journal of Mathematics. The theory of types, made to avoid the paradox of the set of all sets that are not members of themselves.
- [A formulation of the simple theory of types](https://doi.org/10.2307/2266170) - Alonzo Church, 1940, bài báo, Journal of Symbolic Logic. The simple theory of types with the lambda notation for functions, the ancestor of the function types of Lean.
- [The mathematical language AUTOMATH, its usage, and some of its extensions](https://doi.org/10.1007/BFb0060623) - N. G. de Bruijn, 1970, chương sách, Symposium on Automatic Demonstration. The first description in print of Automath, the language for mathematics that de Bruijn started in Eindhoven in 1967, in which a computer checks each line of a proof.
- [An intuitionistic theory of types: predicative part](https://doi.org/10.1016/S0049-237X(08)71945-1) - Per Martin-Löf, 1975, chương sách, Logic Colloquium '73. The predicative type theory that Martin-Löf gave after Girard's paradox, with a sequence of universes in place of a type of all types.
- **The formulae-as-types notion of construction** - W. A. Howard, 1980, chương sách, To H. B. Curry: Essays on Combinatory Logic, Lambda Calculus and Formalism. A manuscript of 1969, printed in 1980 in the volume edited by J. P. Seldin and J. R. Hindley. It matches the proofs of natural deduction with the terms of typed lambda calculus, and reads the quantifiers as dependent types.
- [The calculus of constructions](https://doi.org/10.1016/0890-5401(88)90005-3) - Thierry Coquand và Gérard Huet, 1988, bài báo, Information and Computation. The calculus of constructions, a dependent type theory with an impredicative type of propositions. Its extension with inductive types is the logic of Coq and, with changes, of Lean.
- [Inductively defined types](https://doi.org/10.1007/3-540-52335-9_47) - Thierry Coquand và Christine Paulin, 1990, chương sách, COLOG-88. Adds inductive types, each with its constructors and its recursor, to the calculus of constructions.
- [A simplification of Girard's paradox](https://doi.org/10.1007/BFb0014058) - Antonius J. C. Hurkens, 1995, chương sách, Typed Lambda Calculi and Applications, TLCA 1995. A short term of type False in a type theory with a type of all types, which makes Girard's paradox of 1972 small enough to check by hand.
- **Interprétation fonctionnelle et élimination des coupures de l'arithmétique d'ordre supérieur** - Jean-Yves Girard, 1972, luận án, Université Paris VII (thèse d'État). The thesis that introduces System F, the polymorphic lambda calculus, and shows that a type theory with a type of all types is inconsistent (Girard's paradox).
- [Natural Number Game](https://adam.math.hhu.de/#/g/leanprover-community/nng4) - Kevin Buzzard và Mohammad Pedramfar, 2023, trang web (miễn phí), Lean Game Server, Heinrich Heine University Düsseldorf. A game in the browser that builds the natural numbers in Lean 4 from zero and successor, and proves the rules of addition, multiplication and order with a few tactics.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura và cs., 2024, trang web (miễn phí), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.

### Chương 3. Chứng minh bằng tactic và chứng minh bằng hạng thức

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f4/tactic-and-term-proofs/).

Khái niệm chính: trạng thái tactic, hạng thức chứng minh, chứng minh bằng tactic, chứng minh bằng hạng thức, sự tinh chế, nhân kiểm tra, tiêu chuẩn de Bruijn, các tiên đề chuẩn.

- [Edinburgh LCF: A Mechanised Logic of Computation](https://doi.org/10.1007/3-540-09724-4) - Michael J. Gordon, Robin Milner và cs., 1979, sách, Springer. The system LCF and its language ML. Theorems form an abstract type that only the rules of inference can make, and tactics and tacticals build proofs backwards from a goal.
- [Axiom of choice and complementation](https://doi.org/10.1090/S0002-9939-1975-0373893-X) - Radu Diaconescu, 1975, bài báo (miễn phí), Proceedings of the American Mathematical Society. Shows that a topos in which the axiom of choice holds is Boolean. Read in logic, the axiom of choice gives the law of the excluded middle.
- [The challenge of computer mathematics](https://doi.org/10.1098/rsta.2005.1650) - Henk Barendregt và Freek Wiedijk, 2005, bài báo (miễn phí), Philosophical Transactions of the Royal Society A. A survey of proof assistants. It names the de Bruijn criterion, that a proof assistant should make proofs that a small independent program can check.
- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, bài báo (miễn phí), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura và Sebastian Ullrich, 2021, chương sách (miễn phí), Automated Deduction, CADE 28. The design of Lean 4.
- [The mathematical language AUTOMATH, its usage, and some of its extensions](https://doi.org/10.1007/BFb0060623) - N. G. de Bruijn, 1970, chương sách, Symposium on Automatic Demonstration. The first description in print of Automath, the language for mathematics that de Bruijn started in Eindhoven in 1967, in which a computer checks each line of a proof.
- [Choice implies excluded middle](https://doi.org/10.1002/malq.19780242514) - N. D. Goodman và J. Myhill, 1978, bài báo, Zeitschrift für mathematische Logik und Grundlagen der Mathematik. A one page proof, found apart from Diaconescu, that the axiom of choice in constructive set theory gives the excluded middle.
- [Natural Number Game](https://adam.math.hhu.de/#/g/leanprover-community/nng4) - Kevin Buzzard và Mohammad Pedramfar, 2023, trang web (miễn phí), Lean Game Server, Heinrich Heine University Düsseldorf. A game in the browser that builds the natural numbers in Lean 4 from zero and successor, and proves the rules of addition, multiplication and order with a few tactics.
- [The Mechanics of Proof](https://hrmacbeth.github.io/math2001/) - Heather Macbeth, 2023, bài giảng (miễn phí). A first course in proofs with each proof written in Lean 4 and Mathlib, next to the proof in words.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura và cs., 2024, trang web (miễn phí), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.

### Chương 4. Cấu trúc, lớp và thể hiện

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f4/structures-and-classes/).

Khái niệm chính: cấu trúc, kiểu con, đóng gói, lớp kiểu, thể hiện, tìm kiếm thể hiện, hệ thống cấp bậc đại số, ép kiểu và 1 khái niệm khác.

- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, bài báo (miễn phí), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [Tabled typeclass resolution](https://arxiv.org/abs/2001.04301) - Daniel Selsam, Sebastian Ullrich và cs., 2020, bài báo (miễn phí), arXiv:2001.04301. The instance search of Lean 4. A table of solved goals avoids the exponential cost of towers of diamonds and the loops of cycles of instances.
- [How to make ad-hoc polymorphism less ad hoc](https://doi.org/10.1145/75277.75283) - Philip Wadler và Stephen Blott, 1989, bài báo, Conference Record of the 16th ACM Symposium on Principles of Programming Languages (POPL 1989). The paper that brought type classes into functional programming, as the design for overloading in Haskell.
- [Packaging mathematical structures](https://doi.org/10.1007/978-3-642-03359-9_23) - François Garillot, Georges Gonthier và cs., 2009, bài báo, Theorem Proving in Higher Order Logics (TPHOLs 2009), Lecture Notes in Computer Science 5674. Packed classes, the design of the algebraic hierarchy of the Mathematical Components library in Coq, with records, coercions and type inference.
- [Competing inheritance paths in dependent type theory: a case study in functional analysis](https://doi.org/10.1007/978-3-030-51054-1_1) - Reynald Affeldt, Cyril Cohen và cs., 2020, bài báo, Automated Reasoning (IJCAR 2020), Lecture Notes in Computer Science 12167. Diamonds in hierarchies of structures, and forgetful inheritance, the pattern that keeps the two paths of a diamond definitionally equal.
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) - Jeremy Avigad và Patrick Massot, 2020, trang web (miễn phí), leanprover-community. A tutorial on proofs in Lean with Mathlib, from calculations and logic to sets, functions, structures, linear algebra and analysis. First written for Lean 3 in 2020 and moved to Lean 4 since; it comes with a project to download and work in.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura và cs., 2024, trang web (miễn phí), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.

### Chương 5. Cách sắp xếp và quy ước đặt tên của Mathlib

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f4/mathlib-layout/).

Khái niệm chính: Mathlib, đồ thị import, không gian tên, quy ước đặt tên.

- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, bài báo (miễn phí), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [Growing Mathlib: maintenance of a large scale mathematical library](https://arxiv.org/abs/2508.21593) - Anne Baanen, Matthew Robert Ballard và cs., 2025, bài báo (miễn phí), arXiv:2508.21593. How Mathlib stays whole while it grows. Review by about 30 maintainers and a merge bot, deprecations with a grace period of several months, linters, refactors that cut the build time, and tools for triage.
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) - Jeremy Avigad và Patrick Massot, 2020, trang web (miễn phí), leanprover-community. A tutorial on proofs in Lean with Mathlib, from calculations and logic to sets, functions, structures, linear algebra and analysis. First written for Lean 3 in 2020 and moved to Lean 4 since; it comes with a project to download and work in.
- [Mathlib porting status](https://leanprover-community.github.io/mathlib-port-status/) - The Lean community, 2023, trang web (miễn phí), leanprover-community. The page that followed the port of Mathlib from Lean 3 to Lean 4, file by file. It says that the port was declared complete on 16 July 2023.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura và cs., 2024, trang web (miễn phí), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.

### Chương 6. Tìm bổ đề

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f4/lemma-search/).

Khái niệm chính: tìm kiếm thư viện, tìm kiếm theo mẫu.

- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, bài báo (miễn phí), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [A Semantic Search Engine for Mathlib4](https://arxiv.org/abs/2403.13310) - Guoxiong Gao, Haocheng Ju và cs., 2024, bài báo (miễn phí), arXiv:2403.13310. The search engine LeanSearch. The formal statements of Mathlib are translated into informal ones, the pairs are stored in a database, and a query in words is augmented and matched by semantic search. It also gives a benchmark of search engines for Mathlib.
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) - Jeremy Avigad và Patrick Massot, 2020, trang web (miễn phí), leanprover-community. A tutorial on proofs in Lean with Mathlib, from calculations and logic to sets, functions, structures, linear algebra and analysis. First written for Lean 3 in 2020 and moved to Lean 4 since; it comes with a project to download and work in.
- [Loogle: search Lean and Mathlib by the form of a statement](https://loogle.lean-lang.org/) - Joachim Breitner, 2026, phần mềm (miễn phí). The search service by constants, name parts, subexpression patterns with holes and metavariables, and the shape of the conclusion; filters separated by commas must all match. Source at https://github.com/nomeata/loogle. The service runs its own revision of Mathlib, not the pin of this book.
- [LeanSearchClient: search engines for Lean from within Lean](https://github.com/leanprover-community/LeanSearchClient) - Siddhartha Gadgil, 2026, phần mềm (miễn phí). The commands.
- [Library search, the tactics exact? and apply? (Lean/Meta/Tactic/LibrarySearch.lean)](https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Meta/Tactic/LibrarySearch.lean) - Gabriel Ebner, Joe Hendrix và cs., 2026, phần mềm (miễn phí). The source of exact? and apply? in Lean 4. The conclusions of the imported declarations go into a lazy discrimination tree, with each iff split into its two directions and deprecated names left out; each candidate is applied to the goal, and solve_by_elim closes the new goals from the hypotheses, to depth 6.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 7. Tự động hóa

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f4/automation/).

Khái niệm chính: tập simp, dạng chuẩn tắc, thủ tục quyết định, chứng chỉ, bổ đề Farkas.

- **Beiträge zur Theorie der linearen Ungleichungen** - Theodore S. Motzkin, 1936, sách, Azriel. In German. Dissertation, University of Basel. Takes up the elimination method of Fourier again and proves theorems of the alternative for linear inequalities. An English translation appeared as RAND Corporation Translation 22 (1952).
- **Solution d'une question particulière du calcul des inégalités** - Joseph Fourier, 1826, bài báo (miễn phí), Nouveau Bulletin des Sciences par la Société Philomatique de Paris. In French. Describes the elimination of one variable at a time from a system of linear inequalities. Reprinted in the second volume of the works of Fourier (Paris, 1890), 317-328.
- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, bài báo (miễn phí), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura và Sebastian Ullrich, 2021, chương sách (miễn phí), Automated Deduction, CADE 28. The design of Lean 4.
- [Aesop: White-Box Best-First Proof Search for Lean](https://doi.org/10.1145/3573105.3575671) - Jannis Limperg và Asta Halkjær From, 2023, bài báo hội nghị (miễn phí), Proceedings of the 12th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2023). Describes the Aesop tactic of Lean 4, a best-first search over a tree of goals with safe rules, unsafe rules with success probabilities, and normalization rules, and the script that it can print.
- [Theorie der einfachen Ungleichungen](https://doi.org/10.1515/crll.1902.124.1) - Julius Farkas, 1902, bài báo, Journal für die reine und angewandte Mathematik. In German. Proves that a system of homogeneous linear inequalities implies a further inequality exactly when that inequality is a nonnegative combination of the system, the lemma that now carries the name of Farkas.
- **Über die Vollständigkeit eines gewissen Systems der Arithmetik ganzer Zahlen, in welchem die Addition als einzige Operation hervortritt** - Mojżesz Presburger, 1929, bài báo hội nghị, Comptes Rendus du I Congrès des Mathématiciens des Pays Slaves (Warszawa). In German. Shows by elimination of quantifiers that the first-order theory of the integers with addition and order, but without multiplication, is complete and decidable.
- [Fast Decision Procedures Based on Congruence Closure](https://doi.org/10.1145/322186.322198) - Greg Nelson và Derek C. Oppen, 1980, bài báo, Journal of the ACM. Decides the quantifier-free theory of equality with uninterpreted functions by congruence closure on a graph of terms, and extends the method to the theory of list structure with car, cdr and cons.
- [The Omega test: a fast and practical integer programming algorithm for dependence analysis](https://doi.org/10.1145/125826.125848) - William Pugh, 1991, bài báo hội nghị, Proceedings of the 1991 ACM/IEEE Conference on Supercomputing (Supercomputing '91). Decides systems of linear equations and inequalities over the integers. Equalities are solved first; then variables are eliminated as in Fourier-Motzkin, with the real shadow, the dark shadow and, when these differ, a search over the grey shadow. The omega tactic of Lean is named after this test.
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) - Jeremy Avigad và Patrick Massot, 2020, trang web (miễn phí), leanprover-community. A tutorial on proofs in Lean with Mathlib, from calculations and logic to sets, functions, structures, linear algebra and analysis. First written for Lean 3 in 2020 and moved to Lean 4 since; it comes with a project to download and work in.

### Chương 8. Tập hợp, hàm và thương trong Lean

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f4/sets-functions-quotients/).

Khái niệm chính: tập hợp như vị từ, song ánh đóng gói, tập hữu hạn tường minh, setoid, kiểu thương, phép nâng qua thương, tính ngoại diên của hàm, tính ngoại diên của mệnh đề.

- **Foundations of Constructive Analysis** - Errett Bishop, 1967, sách, McGraw-Hill. Analysis without the law of the excluded middle. It defines a set by the rule that constructs its members together with the relation of equality between them, the idea behind setoids in type theory.
- **Intuitionistic Type Theory** - Per Martin-Löf, 1984, sách, Bibliopolis. Notes by Giovanni Sambin of lectures given in Padua in June 1980. The type theory with dependent function types, dependent pairs and identity types, in which a proposition is the type of its proofs.
- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, bài báo (miễn phí), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- **Ueber eine elementare Frage der Mannigfaltigkeitslehre** - Georg Cantor, 1891, bài báo, Jahresbericht der Deutschen Mathematiker-Vereinigung. In German. The diagonal argument, for sequences of two letters, and the proof that the set of functions from a set to two values is larger than the set. An English translation is in Ewald's source book From Kant to Hilbert, volume 2.
- [A formulation of the simple theory of types](https://doi.org/10.2307/2266170) - Alonzo Church, 1940, bài báo, Journal of Symbolic Logic. The simple theory of types with the lambda notation for functions, the ancestor of the function types of Lean.
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) - Jeremy Avigad và Patrick Massot, 2020, trang web (miễn phí), leanprover-community. A tutorial on proofs in Lean with Mathlib, from calculations and logic to sets, functions, structures, linear algebra and analysis. First written for Lean 3 in 2020 and moved to Lean 4 since; it comes with a project to download and work in.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura và cs., 2024, trang web (miễn phí), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.

### Chương 9. Hình thức hóa trọn vẹn một chương của A1

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f4/formalizing-linear-maps/).

Khái niệm chính: hình thức hóa, phát biểu hình thức.

- [Linear Algebra Done Right](https://linear.axler.net/) - Sheldon Axler, 2024, sách (miễn phí), Springer. [doi](https://doi.org/10.1007/978-3-031-41026-0). Free PDF from the author's site under CC BY-NC.
- [Finite-Dimensional Vector Spaces](https://doi.org/10.1007/978-1-4612-6387-6) - Paul R. Halmos, 1958, sách, Van Nostrand. The book that made the abstract finite-dimensional vector space the standard course; Sections 5 to 8 treat independence, bases and dimension. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics.
- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, bài báo (miễn phí), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) - Jeremy Avigad và Patrick Massot, 2020, trang web (miễn phí), leanprover-community. A tutorial on proofs in Lean with Mathlib, from calculations and logic to sets, functions, structures, linear algebra and analysis. First written for Lean 3 in 2020 and moved to Lean 4 since; it comes with a project to download and work in.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura và cs., 2024, trang web (miễn phí), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.

### Chương 10. Các dự án lớn và bản thiết kế

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f4/large-projects/).

Khái niệm chính: bản thiết kế, đồ thị phụ thuộc.

- [A machine-checked proof of the odd order theorem](https://inria.hal.science/hal-00816699) - Georges Gonthier, Andrea Asperti và cs., 2013, bài báo hội nghị (miễn phí), Interactive Theorem Proving (ITP 2013). [doi](https://doi.org/10.1007/978-3-642-39634-2_14). The report on the six years of work, from 2006 to September 2012, that checked the theorem of Feit and Thompson in Coq with the SSReflect language, together with the libraries on finite groups, linear algebra and Galois theory that the proof needed.
- [A formal proof of the Kepler conjecture](https://doi.org/10.1017/fmp.2017.1) - Thomas Hales, Mark Adams và cs., 2017, bài báo (miễn phí), Forum of Mathematics, Pi. The Flyspeck project, which checked Hales's proof of 1998 on the packing of spheres with the proof assistants HOL Light and Isabelle.
- [Abstraction boundaries and spec driven development in pure mathematics](https://doi.org/10.1090/bull/1831) - Johan Commelin và Adam Topaz, 2024, bài báo (miễn phí), Bulletin of the American Mathematical Society. The two leaders of the Liquid Tensor Experiment describe how they cut the proof into parts with exact formal statements, and how a part can be proved before the objects it speaks about are built.
- [On a conjecture of Marton](https://arxiv.org/abs/2311.05762) - W. T. Gowers, Ben Green và cs., 2025, bài báo (miễn phí), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2025.201.2.5). Proves the polynomial Freiman-Ruzsa conjecture in characteristic 2. The preprint appeared on 9 November 2023, and its second version thanks the Lean project that checked the proof in three weeks.
- [leanblueprint: a plasTeX plugin to build formalization blueprints](https://github.com/PatrickMassot/leanblueprint) - Patrick Massot, 2021, phần mềm (miễn phí). The tool that turns a LaTeX blueprint with the commands \lean, \leanok and \uses into a web page and a PDF with a dependency graph coloured by the state of each node.
- [Towards a Lean proof of Fermat's Last Theorem](https://imperialcollegelondon.github.io/FLT/blueprint/) - Kevin Buzzard và Richard Taylor, 2026, trang web (miễn phí), Imperial College London. The blueprint of the FLT project. Chapter 2 reduces the theorem to two statements on the Galois representation of the Frey curve; later chapters plan the modularity lifting theorems.

### Chương 11. math3-lean được dựng, liên kết với sách và kiểm tra như thế nào

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f4/math3-lean/).

Khái niệm chính: liên kết sách, tích hợp liên tục, ghim bộ công cụ.

- [leanblueprint: a plasTeX plugin to build formalization blueprints](https://github.com/PatrickMassot/leanblueprint) - Patrick Massot, 2021, phần mềm (miễn phí). The tool that turns a LaTeX blueprint with the commands \lean, \leanok and \uses into a web page and a PDF with a dependency graph coloured by the state of each node.
- [elan: the Lean version manager](https://github.com/leanprover/elan) - The elan contributors, 2026, phần mềm (miễn phí). The small tool that installs versions of Lean and picks, in each folder, the version named in the file lean-toolchain, downloading it first if needed. Its README calls it a fork of rustup, the version manager of Rust.
- [Release notes, in: The Lean Language Reference](https://lean-lang.org/doc/reference/latest/releases/) - Lean FRO, 2026, trang web (miễn phí), Lean FRO. The notes of each release of Lean 4 with its date, among them v4.35.0 of 12 October 2026, v4.36.0 of 16 November 2026 and v4.37.0 of 14 December 2026.
- [math3-lean: the Lean library of the Math 3.0 handbook](https://github.com/tamnd/math3-lean) - The math3-lean contributors, 2026, phần mềm (miễn phí). The Lake package Math3 with one library for each volume, the libraries Exercises and Solutions, the attribute book in Math3/Core/Book.lean, the programs bookexport, checkaxioms and checkimports, and the script scripts/ci.sh. Lean and Mathlib v4.36.0.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Library style guidelines](https://mathlib.org/contribute/style.html) - The mathlib Community, 2026, trang web (miễn phí), Mathlib. The rules for code in Mathlib. The part on deprecation says that a renamed declaration keeps a deprecated alias to the new name, that the attribute deprecated needs the date of the deprecation, and that deprecated declarations can be deleted after six months.

## Khóa học

- [Math 2001 The Mechanics of Proof](https://hrmacbeth.github.io/math2001/) - Fordham University, Heather Macbeth, sách, mã nguồn, bài tập (miễn phí). Online book with exercises and paired Lean code, written for Fordham's Math 2001, that teaches proofs by calculation, logic, parity, induction, number theory, functions, sets and relations on paper and in Lean.
- [Formalising Mathematics](https://www.ma.imperial.ac.uk/~buzzard/xena/formalising-mathematics-2024/) - Imperial College London, Kevin Buzzard, mã nguồn, bài giảng, bài tập (miễn phí). Course handbook in Lean 4 with installation notes, Lean tips and a tactic reference, plus a repository of Lean exercise sheets that use mathlib, for final year undergraduates.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [Georges Gonthier](https://en.wikipedia.org/wiki/Georges_Gonthier) - Formal proof. Led the formal proofs in Coq of the four colour theorem and of the Feit-Thompson odd order theorem. Các tập: [F1](../volumes/F1-proofs.md), [F4](../volumes/F4-formal-mathematics.md), [D1](../volumes/D1-discrete-mathematics.md), [D3](../volumes/D3-graph-theory.md). Số công trình được trích dẫn: 3.
- [Johan Commelin](https://leanprover-community.github.io/teams/moderation.html) - Arithmetic geometry and formalized mathematics. Directs the Mathlib Initiative and co-wrote the Lean formalizations of perfectoid spaces, Witt vectors and the Liquid Tensor Experiment. Các tập: [F4](../volumes/F4-formal-mathematics.md), [G13](../volumes/G13-schemes.md), [T5](../volumes/T5-local-fields.md). Số công trình được trích dẫn: 4.
- [Leonardo de Moura](https://leodemoura.github.io/) - Sinh năm 1971, Automated reasoning and theorem proving. Created the Lean theorem prover and the Z3 solver, and co-wrote the Lean system papers and Theorem Proving in Lean 4 that the formal mathematics volumes use. Các tập: [F1](../volumes/F1-proofs.md), [F3](../volumes/F3-set-theory.md), [F4](../volumes/F4-formal-mathematics.md), [F7](../volumes/F7-type-theory.md). Số công trình được trích dẫn: 3.
- [Per Martin-Löf](https://www.su.se/english/profiles/pml-1.181801) - Sinh năm 1942, Type theory and logic. Developed intuitionistic type theory as a constructive foundation of mathematics, and gave a definition of random sequences, now called Martin-Löf randomness. Các tập: [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Số công trình được trích dẫn: 4.
- [Alonzo Church](https://mathshistory.st-andrews.ac.uk/Biographies/Church/) - 1903 đến 1995, Logic and lambda calculus. Created the lambda calculus, stated Church's thesis, proved that first-order logic is undecidable, and wrote The Calculi of Lambda-Conversion. Các tập: [F2](../volumes/F2-logic.md), [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Số công trình được trích dẫn: 6.
- [Georg Cantor](https://mathshistory.st-andrews.ac.uk/Biographies/Cantor/) - 1845 đến 1918, Set theory and real analysis. Founded set theory, proved that the rational and algebraic numbers are countable but the real numbers are not, and built the transfinite ordinal and cardinal numbers. Các tập: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F4](../volumes/F4-formal-mathematics.md), [A5](../volumes/A5-galois-theory.md), [N1](../volumes/N1-calculus.md), [N3](../volumes/N3-real-analysis.md), [N6](../volumes/N6-measure.md) và 3 tập khác. Số công trình được trích dẫn: 9.
- [Haskell B. Curry](https://mathshistory.st-andrews.ac.uk/Biographies/Curry/) - 1900 đến 1982, Combinatory logic. Developed combinatory logic in papers from the 1930s and in the book Combinatory Logic, written with Robert Feys. Các tập: [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Số công trình được trích dẫn: 4.
- [Henk Barendregt](https://www.cs.ru.nl/~henk/) - Sinh năm 1947, Lambda calculus and type theory. Wrote the monograph The Lambda Calculus, its Syntax and Semantics, and a sequel on typed lambda calculi that gives the lambda cube, a classification of type systems. Các tập: [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Số công trình được trích dẫn: 4.
- [John Myhill](https://en.wikipedia.org/wiki/John_Myhill) - 1923 đến 1987, Logic and computability. Proved the Myhill isomorphism theorem of computability and, with Nerode, the theorem that characterizes regular languages, and showed with Goodman that the axiom of choice implies excluded middle. Các tập: [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md), [F9](../volumes/F9-forcing.md). Số công trình được trích dẫn: 3.
- [Sheldon Axler](https://axler.net/) - Sinh năm 1949, Linear algebra and operator theory. Wrote Linear Algebra Done Right, which builds linear algebra on linear maps and puts determinants at the end, and gives the book as a free PDF. Các tập: [S18](../volumes/S18-exponentials-and-logarithms.md), [S19](../volumes/S19-trigonometry.md), [S24](../volumes/S24-precalculus.md), [F4](../volumes/F4-formal-mathematics.md), [A1](../volumes/A1-linear-algebra.md), [A2](../volumes/A2-advanced-linear-algebra.md), [N2](../volumes/N2-multivariable-calculus.md), [N5](../volumes/N5-complex-analysis.md). Số công trình được trích dẫn: 3.
- **Assia Mahboubi** - Các tập: [F4](../volumes/F4-formal-mathematics.md). Số công trình được trích dẫn: 3.
- **Alexey Solovyev** - Các tập: [S7](../volumes/S7-shapes-area-and-volume.md), [F1](../volumes/F1-proofs.md), [F4](../volumes/F4-formal-mathematics.md). Số công trình được trích dẫn: 2.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Loogle: search Lean and Mathlib by the form of a statement](https://loogle.lean-lang.org/) - Joachim Breitner, 2026, phần mềm (miễn phí). The search service by constants, name parts, subexpression patterns with holes and metavariables, and the shape of the conclusion; filters separated by commas must all match. Source at https://github.com/nomeata/loogle. The service runs its own revision of Mathlib, not the pin of this book.
- [Towards a Lean proof of Fermat's Last Theorem](https://imperialcollegelondon.github.io/FLT/blueprint/) - Kevin Buzzard và Richard Taylor, 2026, trang web (miễn phí), Imperial College London. The blueprint of the FLT project. Chapter 2 reduces the theorem to two statements on the Galois representation of the Frey curve; later chapters plan the modularity lifting theorems.
- [elan: the Lean version manager](https://github.com/leanprover/elan) - The elan contributors, 2026, phần mềm (miễn phí). The small tool that installs versions of Lean and picks, in each folder, the version named in the file lean-toolchain, downloading it first if needed. Its README calls it a fork of rustup, the version manager of Rust.
- [LeanSearchClient: search engines for Lean from within Lean](https://github.com/leanprover-community/LeanSearchClient) - Siddhartha Gadgil, 2026, phần mềm (miễn phí). The commands.
- [Library search, the tactics exact? and apply? (Lean/Meta/Tactic/LibrarySearch.lean)](https://github.com/leanprover/lean4/blob/v4.36.0/src/Lean/Meta/Tactic/LibrarySearch.lean) - Gabriel Ebner, Joe Hendrix và cs., 2026, phần mềm (miễn phí). The source of exact? and apply? in Lean 4. The conclusions of the imported declarations go into a lazy discrimination tree, with each iff split into its two directions and deprecated names left out; each candidate is applied to the goal, and solve_by_elim closes the new goals from the hypotheses, to depth 6.
- [Lean community website](https://leanprover-community.github.io/) - The Lean community, 2026, trang web (miễn phí), leanprover-community. The pages on how to install Lean and Mathlib, how to meet the community on the Zulip chat (with the channel "new members"), and how to make a minimal working example (mwe.html).
- [Release notes, in: The Lean Language Reference](https://lean-lang.org/doc/reference/latest/releases/) - Lean FRO, 2026, trang web (miễn phí), Lean FRO. The notes of each release of Lean 4 with its date, among them v4.35.0 of 12 October 2026, v4.36.0 of 16 November 2026 and v4.37.0 of 14 December 2026.
- [math3-lean: the Lean library of the Math 3.0 handbook](https://github.com/tamnd/math3-lean) - The math3-lean contributors, 2026, phần mềm (miễn phí). The Lake package Math3 with one library for each volume, the libraries Exercises and Solutions, the attribute book in Math3/Core/Book.lean, the programs bookexport, checkaxioms and checkimports, and the script scripts/ci.sh. Lean and Mathlib v4.36.0.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Library style guidelines](https://mathlib.org/contribute/style.html) - The mathlib Community, 2026, trang web (miễn phí), Mathlib. The rules for code in Mathlib. The part on deprecation says that a renamed declaration keeps a deprecated alias to the new name, that the attribute deprecated needs the date of the deprecation, and that deprecated declarations can be deleted after six months.
- [Growing Mathlib: maintenance of a large scale mathematical library](https://arxiv.org/abs/2508.21593) - Anne Baanen, Matthew Robert Ballard và cs., 2025, bài báo (miễn phí), arXiv:2508.21593. How Mathlib stays whole while it grows. Review by about 30 maintainers and a merge bot, deprecations with a grace period of several months, linters, refactors that cut the build time, and tools for triage.
- [On a conjecture of Marton](https://arxiv.org/abs/2311.05762) - W. T. Gowers, Ben Green và cs., 2025, bài báo (miễn phí), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2025.201.2.5). Proves the polynomial Freiman-Ruzsa conjecture in characteristic 2. The preprint appeared on 9 November 2023, and its second version thanks the Lean project that checked the proof in three weeks.
- [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) - Jeremy Avigad, Leonardo de Moura và cs., 2024, trang web (miễn phí), Lean FRO. The guide to Lean 4 as a language for proofs, from dependent type theory and propositions as types to tactics, inductive types, structures, type classes and the axioms. It is updated with Lean; the year is that of the Lean 4 edition used here.
- [Abstraction boundaries and spec driven development in pure mathematics](https://doi.org/10.1090/bull/1831) - Johan Commelin và Adam Topaz, 2024, bài báo (miễn phí), Bulletin of the American Mathematical Society. The two leaders of the Liquid Tensor Experiment describe how they cut the proof into parts with exact formal statements, and how a part can be proved before the objects it speaks about are built.
- [A Semantic Search Engine for Mathlib4](https://arxiv.org/abs/2403.13310) - Guoxiong Gao, Haocheng Ju và cs., 2024, bài báo (miễn phí), arXiv:2403.13310. The search engine LeanSearch. The formal statements of Mathlib are translated into informal ones, the pairs are stored in a database, and a query in words is augmented and matched by semantic search. It also gives a benchmark of search engines for Mathlib.
- [Natural Number Game](https://adam.math.hhu.de/#/g/leanprover-community/nng4) - Kevin Buzzard và Mohammad Pedramfar, 2023, trang web (miễn phí), Lean Game Server, Heinrich Heine University Düsseldorf. A game in the browser that builds the natural numbers in Lean 4 from zero and successor, and proves the rules of addition, multiplication and order with a few tactics.
- [Aesop: White-Box Best-First Proof Search for Lean](https://doi.org/10.1145/3573105.3575671) - Jannis Limperg và Asta Halkjær From, 2023, bài báo hội nghị (miễn phí), Proceedings of the 12th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2023). Describes the Aesop tactic of Lean 4, a best-first search over a tree of goals with safe rules, unsafe rules with success probabilities, and normalization rules, and the script that it can print.
- [The Mechanics of Proof](https://hrmacbeth.github.io/math2001/) - Heather Macbeth, 2023, bài giảng (miễn phí). A first course in proofs with each proof written in Lean 4 and Mathlib, next to the proof in words.
- [Mathlib porting status](https://leanprover-community.github.io/mathlib-port-status/) - The Lean community, 2023, trang web (miễn phí), leanprover-community. The page that followed the port of Mathlib from Lean 3 to Lean 4, file by file. It says that the port was declared complete on 16 July 2023.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura và Sebastian Ullrich, 2021, chương sách (miễn phí), Automated Deduction, CADE 28. The design of Lean 4.
- [leanblueprint: a plasTeX plugin to build formalization blueprints](https://github.com/PatrickMassot/leanblueprint) - Patrick Massot, 2021, phần mềm (miễn phí). The tool that turns a LaTeX blueprint with the commands \lean, \leanok and \uses into a web page and a PDF with a dependency graph coloured by the state of each node.
- [Competing inheritance paths in dependent type theory: a case study in functional analysis](https://doi.org/10.1007/978-3-030-51054-1_1) - Reynald Affeldt, Cyril Cohen và cs., 2020, bài báo, Automated Reasoning (IJCAR 2020), Lecture Notes in Computer Science 12167. Diamonds in hierarchies of structures, and forgetful inheritance, the pattern that keeps the two paths of a diamond definitionally equal.
- [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) - Jeremy Avigad và Patrick Massot, 2020, trang web (miễn phí), leanprover-community. A tutorial on proofs in Lean with Mathlib, from calculations and logic to sets, functions, structures, linear algebra and analysis. First written for Lean 3 in 2020 and moved to Lean 4 since; it comes with a project to download and work in.
- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, bài báo (miễn phí), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [Tabled typeclass resolution](https://arxiv.org/abs/2001.04301) - Daniel Selsam, Sebastian Ullrich và cs., 2020, bài báo (miễn phí), arXiv:2001.04301. The instance search of Lean 4. A table of solved goals avoids the exponential cost of towers of diamonds and the loops of cycles of instances.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Tactic`, `Mathlib/Logic`, `Mathlib/LinearAlgebra` (`Mathlib/LinearAlgebra/Dimension` for rank-nullity), `Mathlib/Data`; the volume is a guide to the library as a whole.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
