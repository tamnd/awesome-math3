# F2 Logic

Trang này bằng tiếng Anh: [English](../../volumes/F2-logic.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F2

Đại học, năm 2. Trạng thái: đã phát hành. Độ dài: 400 trang.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/f2/) - Tập sách trên trang web, theo từng chương.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/F2-logic-vi.pdf) - Bản tiếng Việt của tập sách trong một tệp PDF, từ bản phát hành mới nhất.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/F2-logic-vi.epub) - Bản tiếng Việt của tập sách dưới dạng sách điện tử, từ bản phát hành mới nhất.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/F2-logic.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/F2-logic.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [F1 Chứng minh](../volumes/F1-proofs.md).

Đọc tiếp: [F5 Tính toán được](../volumes/F5-computability.md), [F7 Lý thuyết kiểu](../volumes/F7-type-theory.md), [F8 Lý thuyết mô hình](../volumes/F8-model-theory.md), [F9 Phương pháp forcing](../volumes/F9-forcing.md), [F10 Lý thuyết topos](../volumes/F10-topos-theory.md), [A14 Dàn và đại số phổ dụng](../volumes/A14-lattices-universal-algebra.md).

## Vì sao nên đọc

F1 used logic; this volume makes logic itself the object of study. You learn what a proof is as a mathematical object, and why every consistent first-order theory has a model, a fact that gives nonstandard numbers and infinitesimals with no extra cost.

**Cột mốc.** Gödel's completeness theorem: a first-order theory is consistent if and only if it has a model; with its corollaries, the compactness theorem and the Löwenheim-Skolem theorems.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, sách, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, sách, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Mathematical Logic](https://doi.org/10.1007/978-3-030-73839-6) - Heinz-Dieter Ebbinghaus, Jörg Flum và cs., 2021, sách, Springer. A course in first-order logic with a sequent calculus, the completeness theorem, and the theorems of Lindström on the limits of first-order logic.
- [Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens](https://archive.org/details/rcin.org.pl.WA35_20448_6464_Begriffsschrift_50430) - Gottlob Frege, 1879, sách (miễn phí), Louis Nebert. In German. The first formal language for logic with implication, negation and quantifiers, and rules of proof for it.
- [Models of Peano Arithmetic](https://doi.org/10.1093/oso/9780198532132.001.0001) - Richard Kaye, 1991, sách, Oxford University Press. A course on the models of first-order Peano arithmetic. It treats the order type of countable nonstandard models, overspill, the arithmetized completeness theorem, Tennenbaum's theorem and the independence results of Paris and Harrington.

## Các chương

### Chương 1. Công thức mệnh đề và bảng chân trị

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f2/propositional-formulas/).

Khái niệm chính: biến mệnh đề, công thức mệnh đề, cây cấu tạo, tính đọc duy nhất, quy nạp theo công thức, công thức con, phép gán chân trị, thỏa được và 1 khái niệm khác.

- [Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens](https://archive.org/details/rcin.org.pl.WA35_20448_6464_Begriffsschrift_50430) - Gottlob Frege, 1879, sách (miễn phí), Louis Nebert. In German. The first formal language for logic with implication, negation and quantifiers, and rules of proof for it.
- **From Frege to Gödel: A Source Book in Mathematical Logic, 1879-1931** - Jean van Heijenoort, 1967, sách, Harvard University Press. Edited by van Heijenoort. English translations of the founding papers of logic and set theory, with introductions. Russell's letter to Frege of 1902 and Frege's reply are on pages 124 to 128, and Zermelo's axioms of 1908 on pages 199 to 215.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, sách, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, sách, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Introduction to a general theory of elementary propositions](https://doi.org/10.2307/2370324) - Emil L. Post, 1921, bài báo, American Journal of Mathematics. Truth tables as a method, the proof that the tautologies are exactly the provable formulas, and sets of connectives that express all others.

### Chương 2. Dạng chuẩn, đại số Boole và bài toán thỏa được

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f2/boolean-algebras-sat/).

Khái niệm chính: literal, mệnh đề tuyển, dạng chuẩn hội, dạng chuẩn tuyển, hàm Boole, đầy đủ hàm, đại số Boole, đại số Lindenbaum và 10 khái niệm khác.

- [An Investigation of the Laws of Thought, on Which Are Founded the Mathematical Theories of Logic and Probabilities](https://www.gutenberg.org/ebooks/15114) - George Boole, 1854, sách (miễn phí), Walton and Maberly. Logic as an algebra of symbols, with 1 for the whole and 0 for nothing.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, sách, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Introduction to Boolean Algebras](https://doi.org/10.1007/978-0-387-68436-9) - Steven Givant và Paul Halmos, 2009, sách, Springer. A course on Boolean algebras for undergraduates, with atoms, filters, ultrafilters and the representation theorem of Stone.
- [Sets of independent postulates for the algebra of logic](https://doi.org/10.1090/S0002-9947-1904-1500675-4) - Edward V. Huntington, 1904, bài báo (miễn phí), Transactions of the American Mathematical Society. Gives several sets of axioms for the algebra of logic, and proves for each set that no axiom follows from the others, by a model in which that axiom fails and the others hold.
- [The theory of representations for Boolean algebras](https://doi.org/10.1090/S0002-9947-1936-1501865-8) - Marshall H. Stone, 1936, bài báo (miễn phí), Transactions of the American Mathematical Society. Proves that every Boolean algebra is isomorphic to an algebra of sets, and studies Boolean algebras as rings in which each element is its own square.
- [A symbolic analysis of relay and switching circuits](https://doi.org/10.1109/T-AIEE.1938.5057767) - Claude E. Shannon, 1938, bài báo, Transactions of the American Institute of Electrical Engineers. Switches in series and in parallel compute "and" and "or", so the algebra of logic designs circuits.
- [The problem of simplifying truth functions](https://doi.org/10.1080/00029890.1952.11988183) - W. V. Quine, 1952, bài báo, The American Mathematical Monthly. Defines the prime implicants of a truth function and shows how to find a shortest disjunctive normal form among the disjunctions of prime implicants.
- [A computing procedure for quantification theory](https://doi.org/10.1145/321033.321034) - Martin Davis và Hilary Putnam, 1960, bài báo, Journal of the ACM. A procedure for the satisfiability of sets of clauses, with the rule for one-literal clauses, the rule for pure literals and the elimination of a variable by resolution.
- [A machine program for theorem-proving](https://doi.org/10.1145/368273.368557) - Martin Davis, George Logemann và cs., 1962, bài báo, Communications of the ACM. Replaces the elimination of a variable in the procedure of Davis and Putnam by splitting on the variable, which saves memory. The result is the DPLL procedure.
- [The complexity of theorem-proving procedures](https://doi.org/10.1145/800157.805047) - Stephen A. Cook, 1971, bài báo hội nghị, Proceedings of the Third Annual ACM Symposium on Theory of Computing. Proves that the satisfiability of propositional formulas is as hard as every problem that a nondeterministic machine solves in polynomial time, the start of the theory of NP-completeness.
- [The intractability of resolution](https://doi.org/10.1016/0304-3975(85)90144-6) - Armin Haken, 1985, bài báo, Theoretical Computer Science. Proves that each refutation of the pigeonhole formulas by resolution has a number of steps exponential in the number of holes.

### Chương 3. Suy diễn tự nhiên cho logic mệnh đề

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f2/propositional-deduction/).

Khái niệm chính: suy diễn tự nhiên, quy tắc suy luận, phép suy dẫn, được rút bỏ, suy dẫn được, quy tắc đưa vào, quy tắc loại bỏ, quy về vô lý và 3 khái niệm khác.

- [Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens](https://archive.org/details/rcin.org.pl.WA35_20448_6464_Begriffsschrift_50430) - Gottlob Frege, 1879, sách (miễn phí), Louis Nebert. In German. The first formal language for logic with implication, negation and quantifiers, and rules of proof for it.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, sách, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, sách, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Untersuchungen über das logische Schließen. I](https://doi.org/10.1007/BF01201353) - Gerhard Gentzen, 1935, bài báo, Mathematische Zeitschrift. In German. Natural deduction (the calculi NJ and NK), with rules to introduce and to use each connective and quantifier, and the calculus of sequents (LJ and LK). Gentzen writes the universal quantifier as an upside-down A.
- **The formulae-as-types notion of construction** - W. A. Howard, 1980, chương sách, To H. B. Curry: Essays on Combinatory Logic, Lambda Calculus and Formalism. A manuscript of 1969, printed in 1980 in the volume edited by J. P. Seldin and J. R. Hindley. It matches the proofs of natural deduction with the terms of typed lambda calculus, and reads the quantifiers as dependent types.

### Chương 4. Tính đúng đắn và tính đầy đủ của logic mệnh đề

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f2/propositional-completeness/).

Khái niệm chính: định lý đúng đắn, tập phi mâu thuẫn, tập phi mâu thuẫn tối đại, bổ đề Lindenbaum, định lý đầy đủ, khả thỏa hữu hạn, định lý compact, cây xâu nhị phân và 1 khái niệm khác.

- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, sách, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, sách, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Introduction to a general theory of elementary propositions](https://doi.org/10.2307/2370324) - Emil L. Post, 1921, bài báo, American Journal of Mathematics. Truth tables as a method, the proof that the tautologies are exactly the provable formulas, and sets of connectives that express all others.
- [A colour problem for infinite graphs and a problem in the theory of relations](https://doi.org/10.1016/s1385-7258(51)50053-7) - N. G. de Bruijn và Paul Erdős, 1951, bài báo, Indagationes Mathematicae (Proceedings). An infinite graph can be coloured with k colours when each of its finite subgraphs can.
- [Three uses of the Herbrand-Gentzen theorem in relating model theory and proof theory](https://doi.org/10.2307/2963594) - William Craig, 1957, bài báo, Journal of Symbolic Logic. The interpolation theorem for first-order logic, proved from the theorem of Herbrand and Gentzen.

### Chương 5. Ngôn ngữ bậc nhất và cấu trúc

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f2/first-order-languages/).

Khái niệm chính: ngôn ngữ bậc nhất, ký hiệu hằng, ký hiệu hàm, ký hiệu quan hệ, hạng thức, công thức bậc nhất, xuất hiện tự do, câu và 10 khái niệm khác.

- [Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens](https://archive.org/details/rcin.org.pl.WA35_20448_6464_Begriffsschrift_50430) - Gottlob Frege, 1879, sách (miễn phí), Louis Nebert. In German. The first formal language for logic with implication, negation and quantifiers, and rules of proof for it.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, sách, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, sách, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Mathematical Logic](https://doi.org/10.1007/978-3-030-73839-6) - Heinz-Dieter Ebbinghaus, Jörg Flum và cs., 2021, sách, Springer. A course in first-order logic with a sequent calculus, the completeness theorem, and the theorems of Lindström on the limits of first-order logic.
- [On the algebra of logic: a contribution to the philosophy of notation](https://doi.org/10.2307/2369451) - Charles S. Peirce, 1885, bài báo, American Journal of Mathematics. Introduces the word "quantifier" and writes the two quantifiers as a sum and a product over all objects, the long "or" and the long "and".
- [Der Wahrheitsbegriff in den formalisierten Sprachen](https://doi.org/10.1515/9783112611302-018) - Alfred Tarski, 1971, chương sách, Logik-Texte: Kommentierte Auswahl zur Geschichte der modernen Logik. In German. A reprint of Tarski's paper on the concept of truth in formalized languages, which defines the satisfaction of a formula by recursion on the formula and the truth of a sentence from it.

### Chương 6. Suy diễn tự nhiên cho logic bậc nhất

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f2/first-order-deduction/).

Khái niệm chính: điều kiện biến riêng, các quy tắc cho đẳng thức, suy diễn bậc nhất, định lý đúng đắn cho logic bậc nhất, lý thuyết phi mâu thuẫn.

- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, sách, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, sách, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Mathematical Logic](https://doi.org/10.1007/978-3-030-73839-6) - Heinz-Dieter Ebbinghaus, Jörg Flum và cs., 2021, sách, Springer. A course in first-order logic with a sequent calculus, the completeness theorem, and the theorems of Lindström on the limits of first-order logic.
- [Untersuchungen über das logische Schließen. I](https://doi.org/10.1007/BF01201353) - Gerhard Gentzen, 1935, bài báo, Mathematische Zeitschrift. In German. Natural deduction (the calculi NJ and NK), with rules to introduce and to use each connective and quantifier, and the calculus of sequents (LJ and LK). Gentzen writes the universal quantifier as an upside-down A.

### Chương 7. Định lý đầy đủ của Gödel theo phương pháp Henkin

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f2/first-order-completeness/).

Khái niệm chính: nhân chứng Henkin, lý thuyết Henkin, mô hình hạng thức, định lý tồn tại mô hình, định lý đầy đủ của Gödel.

- [First-Order Logic](https://doi.org/10.1007/978-3-642-86718-7) - Raymond M. Smullyan, 1968, sách, Springer. Analytic tableaux, Hintikka sets and a proof of completeness by the search for a countermodel.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, sách, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, sách, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Mathematical Logic](https://doi.org/10.1007/978-3-030-73839-6) - Heinz-Dieter Ebbinghaus, Jörg Flum và cs., 2021, sách, Springer. A course in first-order logic with a sequent calculus, the completeness theorem, and the theorems of Lindström on the limits of first-order logic.
- [Die Vollständigkeit der Axiome des logischen Funktionenkalküls](https://doi.org/10.1007/BF01696781) - Kurt Gödel, 1930, bài báo, Monatshefte für Mathematik und Physik. The first proof that the axioms and rules of first-order logic derive each valid formula, from Gödel's thesis.
- [A note on the Entscheidungsproblem](https://doi.org/10.2307/2269326) - Alonzo Church, 1936, bài báo, Journal of Symbolic Logic. The proof that no effective method decides whether a formula of first-order logic is valid.
- [On computable numbers, with an application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230) - Alan M. Turing, 1937, bài báo, Proceedings of the London Mathematical Society. Turing machines, and a second proof, independent of Church's, that validity in first-order logic is not decidable.
- [The completeness of the first-order functional calculus](https://doi.org/10.2307/2267044) - Leon Henkin, 1949, bài báo, Journal of Symbolic Logic. The proof of completeness with new constants as witnesses and a model built from the terms, the proof of Chapter 7.

### Chương 8. Tính compact và các định lý Löwenheim-Skolem

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f2/compactness-lowenheim-skolem/).

Khái niệm chính: định lý compact của logic bậc nhất, mô hình không chuẩn, siêu tích, định lý Łoś, tương đương sơ cấp, cấu trúc con sơ cấp, tiêu chuẩn Tarski-Vaught, phép nhúng sơ cấp và 2 khái niệm khác.

- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, sách, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, sách, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Mathematical Logic](https://doi.org/10.1007/978-3-030-73839-6) - Heinz-Dieter Ebbinghaus, Jörg Flum và cs., 2021, sách, Springer. A course in first-order logic with a sequent calculus, the completeness theorem, and the theorems of Lindström on the limits of first-order logic.
- [Über die Nicht-charakterisierbarkeit der Zahlenreihe mittels endlich oder abzählbar unendlich vieler Aussagen mit ausschliesslich Zahlenvariablen](https://doi.org/10.4064/fm-23-1-150-161) - Thoralf Skolem, 1934, bài báo (miễn phí), Fundamenta Mathematicae. Builds a model of the true sentences of arithmetic that is not isomorphic to the natural numbers, the first nonstandard model of arithmetic.
- [Über Möglichkeiten im Relativkalkül](https://doi.org/10.1007/BF01458217) - Leopold Löwenheim, 1915, bài báo, Mathematische Annalen. Proves, in the calculus of relatives, that a first-order sentence with an infinite model has a countable model, the first form of the downward theorem of Löwenheim and Skolem.
- [Die Vollständigkeit der Axiome des logischen Funktionenkalküls](https://doi.org/10.1007/BF01696781) - Kurt Gödel, 1930, bài báo, Monatshefte für Mathematik und Physik. The first proof that the axioms and rules of first-order logic derive each valid formula, from Gödel's thesis.
- [Quelques remarques, théorèmes et problèmes sur les classes définissables d'algèbres](https://doi.org/10.1016/S0049-237X(09)70306-4) - Jerzy Łoś, 1955, chương sách, Mathematical Interpretation of Formal Systems. Introduces the ultraproduct of structures and proves the theorem that a formula holds in an ultraproduct exactly when the set of factors in which it holds lies in the ultrafilter.
- [On extensions of elementary logic](https://doi.org/10.1111/j.1755-2567.1969.tb00356.x) - Per Lindström, 1969, bài báo, Theoria. Proves that no logic stronger than first-order logic has both the compactness theorem and the downward theorem of Löwenheim and Skolem.

### Chương 9. Tập định nghĩa được, lý thuyết và phép diễn giải

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f2/definability-theories/).

Khái niệm chính: tập định nghĩa được, lý thuyết đóng suy diễn, lớp tiên đề hóa được, lý thuyết đầy đủ, lý thuyết của một cấu trúc, lý thuyết phạm trù, thứ tự tuyến tính trù mật, phương pháp tiến lùi và 4 khái niệm khác.

- [A Decision Method for Elementary Algebra and Geometry](https://doi.org/10.1525/9780520348097) - Alfred Tarski, 1951, sách, University of California Press. Second edition of a RAND report of 1948. Gives a procedure that decides every statement of elementary algebra and geometry over the real numbers. The edition of 1948 was prepared for publication by J. C. C. McKinsey.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, sách, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, sách, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Mathematical Logic](https://doi.org/10.1007/978-3-030-73839-6) - Heinz-Dieter Ebbinghaus, Jörg Flum và cs., 2021, sách, Springer. A course in first-order logic with a sequent calculus, the completeness theorem, and the theorems of Lindström on the limits of first-order logic.
- [Beiträge zur Begründung der transfiniten Mengenlehre](https://doi.org/10.1007/BF02124929) - Georg Cantor, 1895, bài báo, Mathematische Annalen. In German. The first part of Cantor's last account of his set theory. It opens with his description of a set as a collection of definite and separate objects into a whole.
- [Some theorems on deducibility](https://doi.org/10.2307/1968352) - Cooper Harold Langford, 1926, bài báo, Annals of Mathematics. Shows by elimination of quantifiers that the axioms of dense linear order, with each choice of endpoints, decide every sentence about the order.
- **Über die Vollständigkeit eines gewissen Systems der Arithmetik ganzer Zahlen, in welchem die Addition als einzige Operation hervortritt** - Mojżesz Presburger, 1929, bài báo hội nghị, Comptes Rendus du I Congrès des Mathématiciens des Pays Slaves (Warszawa). In German. Shows by elimination of quantifiers that the first-order theory of the integers with addition and order, but without multiplication, is complete and decidable.
- [Applications of the Löwenheim-Skolem-Tarski theorem to problems of completeness and decidability](https://doi.org/10.1016/S1385-7258(54)50058-2) - Robert L. Vaught, 1954, bài báo, Indagationes Mathematicae (Proceedings). Proves that a theory with no finite models that is categorical in some infinite size is complete, and uses the test to show that several theories are complete and decidable.
- [An application of games to the completeness problem for formalized theories](https://doi.org/10.4064/fm-49-2-129-141) - Andrzej Ehrenfeucht, 1961, bài báo, Fundamenta Mathematicae. Describes the game of two players on two structures and proves that the second player wins the game of n rounds exactly when the structures satisfy the same sentences of quantifier rank at most n.
- [Injective endomorphisms of varieties and schemes](https://doi.org/10.2140/pjm.1969.31.1) - James Ax, 1969, bài báo, Pacific Journal of Mathematics. Proves that an injective polynomial map of an algebraic variety into itself is surjective, with a reduction to finite fields.

### Chương 10. Số học Peano và các mô hình không chuẩn của nó

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f2/peano-arithmetic/).

Khái niệm chính: số học Robinson, lược đồ tiên đề, lược đồ quy nạp, số học Peano, số hạng số, mô hình chuẩn của số học, công thức bị chặn, tràn và 2 khái niệm khác.

- [Was sind und was sollen die Zahlen?](https://www.gutenberg.org/ebooks/21016) - Richard Dedekind, 1888, sách (miễn phí), Vieweg. In German. Defines simply infinite systems, which are the Peano systems of F1 Chapter 11, proves the recursion theorem, and proves that any two such systems are isomorphic. The English translation by Wooster W. Beman, The Nature and Meaning of Numbers, is the second essay of Essays on the Theory of Numbers (1901), free at Project Gutenberg.
- [Models of Peano Arithmetic](https://doi.org/10.1093/oso/9780198532132.001.0001) - Richard Kaye, 1991, sách, Oxford University Press. A course on the models of first-order Peano arithmetic. It treats the order type of countable nonstandard models, overspill, the arithmetized completeness theorem, Tennenbaum's theorem and the independence results of Paris and Harrington.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, sách, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [Logic and Structure](https://doi.org/10.1007/978-1-4471-4558-5) - Dirk van Dalen, 2013, sách, Springer. Universitext. A course in propositional and predicate logic with natural deduction, completeness and an introduction to intuitionistic logic. Chapter 2 treats propositional logic, with formulas, induction on formulas and semantics.
- [Mathematical Logic](https://doi.org/10.1007/978-3-030-73839-6) - Heinz-Dieter Ebbinghaus, Jörg Flum và cs., 2021, sách, Springer. A course in first-order logic with a sequent calculus, the completeness theorem, and the theorems of Lindström on the limits of first-order logic.
- [Über die Nicht-charakterisierbarkeit der Zahlenreihe mittels endlich oder abzählbar unendlich vieler Aussagen mit ausschliesslich Zahlenvariablen](https://doi.org/10.4064/fm-23-1-150-161) - Thoralf Skolem, 1934, bài báo (miễn phí), Fundamenta Mathematicae. Builds a model of the true sentences of arithmetic that is not isomorphic to the natural numbers, the first nonstandard model of arithmetic.
- **The principles of arithmetic, presented by a new method** - Giuseppe Peano, chương sách. The English translation of Arithmetices principia, nova methodo exposita (Turin, Fratres Bocca, 1889), in which Peano states his axioms for the natural numbers in a new logical notation.
- **Über die Vollständigkeit eines gewissen Systems der Arithmetik ganzer Zahlen, in welchem die Addition als einzige Operation hervortritt** - Mojżesz Presburger, 1929, bài báo hội nghị, Comptes Rendus du I Congrès des Mathématiciens des Pays Slaves (Warszawa). In German. Shows by elimination of quantifiers that the first-order theory of the integers with addition and order, but without multiplication, is complete and decidable.
- [On the restricted ordinal theorem](https://doi.org/10.2307/2268019) - R. L. Goodstein, 1944, bài báo, Journal of Symbolic Logic. Introduces the sequences now named for Goodstein and proves that each of them reaches 0, by an argument with ordinals.
- [A mathematical incompleteness in Peano arithmetic](https://doi.org/10.1016/S0049-237X(08)71130-3) - Jeff Paris và Leo Harrington, 1977, chương sách, Handbook of Mathematical Logic. States a strengthened finite Ramsey theorem that is true in the natural numbers and not provable in Peano arithmetic, the first such statement of a combinatorial kind.
- [Accessible independence results for Peano arithmetic](https://doi.org/10.1112/blms/14.4.285) - Laurie Kirby và Jeff Paris, 1982, bài báo, Bulletin of the London Mathematical Society. Proves that the statement that each Goodstein sequence reaches 0 is true but not provable in Peano arithmetic, and gives a game of the hydra with the same property.

### Chương 11. Phát biểu các định lý bất toàn, và con đường tới F5

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f2/incompleteness/).

Khái niệm chính: đánh số Gödel, hàm β của Gödel, hàm biểu diễn được, bổ đề đường chéo, tính không định nghĩa được của chân lý, vị từ khả chứng, định lý bất toàn.

- [Models of Peano Arithmetic](https://doi.org/10.1093/oso/9780198532132.001.0001) - Richard Kaye, 1991, sách, Oxford University Press. A course on the models of first-order Peano arithmetic. It treats the order type of countable nonstandard models, overspill, the arithmetized completeness theorem, Tennenbaum's theorem and the independence results of Paris and Harrington.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, sách, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- [An Introduction to Gödel's Theorems](https://doi.org/10.1017/CBO9781139149105) - Peter Smith, 2013, sách, Cambridge University Press. A textbook on the incompleteness theorems. It proves them in detail for Robinson arithmetic and Peano arithmetic, with the primitive recursive functions, the diagonal lemma, Rosser's theorem and the derivability conditions.
- [Mathematical Logic](https://doi.org/10.1007/978-3-030-73839-6) - Heinz-Dieter Ebbinghaus, Jörg Flum và cs., 2021, sách, Springer. A course in first-order logic with a sequent calculus, the completeness theorem, and the theorems of Lindström on the limits of first-order logic.
- [Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I](https://doi.org/10.1007/BF01700692) - Kurt Gödel, 1931, bài báo, Monatshefte für Mathematik und Physik. In German. The paper of the incompleteness theorems. It codes formulas and proofs by numbers, defines the relation "x is a proof of y" in a list of definitions by recursion, and builds a sentence that says of itself that it is not provable.
- [A note on the Entscheidungsproblem](https://doi.org/10.2307/2269326) - Alonzo Church, 1936, bài báo, Journal of Symbolic Logic. The proof that no effective method decides whether a formula of first-order logic is valid.
- [Extensions of some theorems of Gödel and Church](https://doi.org/10.2307/2269028) - J. Barkley Rosser, 1936, bài báo, Journal of Symbolic Logic. Replaces the assumption of omega-consistency in Gödel's first incompleteness theorem by consistency, with a sentence that compares the lengths of proofs.
- [On computable numbers, with an application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230) - Alan M. Turing, 1937, bài báo, Proceedings of the London Mathematical Society. Turing machines, and a second proof, independent of Church's, that validity in first-order logic is not decidable.
- [Der Wahrheitsbegriff in den formalisierten Sprachen](https://doi.org/10.1515/9783112611302-018) - Alfred Tarski, 1971, chương sách, Logik-Texte: Kommentierte Auswahl zur Geschichte der modernen Logik. In German. A reprint of Tarski's paper on the concept of truth in formalized languages, which defines the satisfaction of a formula by recursion on the formula and the truth of a sentence from it.

## Khóa học

- [24.241 Logic I](https://ocw.mit.edu/courses/24-241-logic-i-fall-2009/) - MIT OpenCourseWare, Ephraim Glick, Fall 2009, đề thi, bài giảng, bài tập, lời giải (miễn phí). Lecture slides, problem sets with solutions and exams on sentential and predicate logic, truth tables, formal derivations, and soundness and completeness proofs for both systems.
- [C1.2 Gödel's Incompleteness Theorems](https://courses.maths.ox.ac.uk/course/view.php?id=6162) - University of Oxford, Robin Knight, Hilary 2026, bài giảng, bài tập, lời giải (miễn phí). Lecture notes and problem sheets with solutions on Gödel numbering, the diagonal lemma, undefinability of truth, the arithmetical hierarchy, both incompleteness theorems, Löb's theorem and provability logic.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [Alfred Tarski](https://mathshistory.st-andrews.ac.uk/Biographies/Tarski/) - 1901 đến 1983, Logic, set theory and measure. Defined truth in formal languages, showed that the first-order theory of the real numbers is decidable, and with Banach proved that a sphere can be cut into finitely many pieces that form two equal spheres. Các tập: [S16](../volumes/S16-euclidean-geometry.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F5](../volumes/F5-computability.md), [F8](../volumes/F8-model-theory.md), [F9](../volumes/F9-forcing.md), [A14](../volumes/A14-lattices-universal-algebra.md), [N6](../volumes/N6-measure.md) và 2 tập khác. Số công trình được trích dẫn: 12.
- [Kurt Gödel](https://mathshistory.st-andrews.ac.uk/Biographies/Godel/) - 1906 đến 1978, Logic and set theory. Proved the completeness of first-order logic and the incompleteness of arithmetic, and showed that the axiom of choice and the generalized continuum hypothesis are consistent with the other axioms of set theory. Các tập: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md), [F8](../volumes/F8-model-theory.md), [F9](../volumes/F9-forcing.md), [F13](../volumes/F13-proof-theory.md). Số công trình được trích dẫn: 7.
- [Martin Davis](https://mathshistory.st-andrews.ac.uk/Biographies/Davis/) - 1928 đến 2023, Computability and logic. Worked with Putnam and Julia Robinson on Hilbert's tenth problem, explained its negative solution in a paper, and wrote the textbook Computability and Unsolvability. Các tập: [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [D12](../volumes/D12-algorithms.md). Số công trình được trích dẫn: 5.
- [Alan M. Turing](https://mathshistory.st-andrews.ac.uk/Biographies/Turing/) - 1912 đến 1954, Computability and computer science. Defined the Turing machine and the computable numbers in his 1936 paper on the Entscheidungsproblem, the model of computation that the computability and algorithm volumes start from. Các tập: [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md), [D12](../volumes/D12-algorithms.md), [C1](../volumes/C1-numerical-analysis.md), [C3](../volumes/C3-numerical-linear-algebra.md). Số công trình được trích dẫn: 4.
- [Alonzo Church](https://mathshistory.st-andrews.ac.uk/Biographies/Church/) - 1903 đến 1995, Logic and lambda calculus. Created the lambda calculus, stated Church's thesis, proved that first-order logic is undecidable, and wrote The Calculi of Lambda-Conversion. Các tập: [F2](../volumes/F2-logic.md), [F4](../volumes/F4-formal-mathematics.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Số công trình được trích dẫn: 6.
- [Emil L. Post](https://mathshistory.st-andrews.ac.uk/Biographies/Post/) - 1897 đến 1954, Logic and computability. Proved propositional logic complete with truth tables, proposed a machine model of computation in 1936, studied recursively enumerable sets and degrees of unsolvability, and showed the word problem for semigroups unsolvable. Các tập: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [N23](../volumes/N23-special-functions-asymptotics-approximation.md). Số công trình được trích dẫn: 8.
- [Georg Cantor](https://mathshistory.st-andrews.ac.uk/Biographies/Cantor/) - 1845 đến 1918, Set theory and real analysis. Founded set theory, proved that the rational and algebraic numbers are countable but the real numbers are not, and built the transfinite ordinal and cardinal numbers. Các tập: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F4](../volumes/F4-formal-mathematics.md), [A5](../volumes/A5-galois-theory.md), [N1](../volumes/N1-calculus.md), [N3](../volumes/N3-real-analysis.md), [N6](../volumes/N6-measure.md) và 4 tập khác. Số công trình được trích dẫn: 9.
- [Gerhard Gentzen](https://mathshistory.st-andrews.ac.uk/Biographies/Gentzen/) - 1909 đến 1945, Proof theory. Introduced natural deduction and the sequent calculus, and gave a consistency proof for the arithmetic of the natural numbers with induction. Các tập: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F7](../volumes/F7-type-theory.md), [F13](../volumes/F13-proof-theory.md). Số công trình được trích dẫn: 3.
- [Hilary Putnam](https://en.wikipedia.org/wiki/Hilary_Putnam) - 1926 đến 2016, Philosophy, logic and computability. Worked with Davis and Julia Robinson toward the proof that Hilbert's tenth problem is unsolvable, and with Davis gave the Davis-Putnam procedure for the satisfiability problem. Các tập: [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [D12](../volumes/D12-algorithms.md). Số công trình được trích dẫn: 4.
- [J. Barkley Rosser](https://en.wikipedia.org/wiki/J._Barkley_Rosser) - 1907 đến 1989, Logic and lambda calculus. Proved with Church the Church-Rosser theorem of the lambda calculus, showed with Kleene that the original lambda calculus is inconsistent, and strengthened Gödel's first incompleteness theorem by Rosser's trick. Các tập: [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md). Số công trình được trích dẫn: 3.
- [Richard Dedekind](https://mathshistory.st-andrews.ac.uk/Biographies/Dedekind/) - 1831 đến 1916, Algebraic number theory and the foundations of the numbers. Defined ideals, the ring of integers of a number field and the different, and built the real numbers from cuts of the rationals. Các tập: [S12](../volumes/S12-geometry-and-transformations.md), [S16](../volumes/S16-euclidean-geometry.md), [S18](../volumes/S18-exponentials-and-logarithms.md), [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F5](../volumes/F5-computability.md), [F12](../volumes/F12-history-of-mathematics.md) và 10 tập khác. Số công trình được trích dẫn: 10.
- [Thoralf Skolem](https://mathshistory.st-andrews.ac.uk/Biographies/Skolem/) - 1887 đến 1963, Logic, set theory and number theory. Gave the Löwenheim-Skolem theorem and Skolem's paradox, improved Zermelo's axioms of set theory, built arithmetic on recursive definitions, and constructed a nonstandard model of arithmetic. Các tập: [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md), [F8](../volumes/F8-model-theory.md), [F9](../volumes/F9-forcing.md), [A6](../volumes/A6-modules.md), [T2](../volumes/T2-algebraic-number-theory.md), [T8](../volumes/T8-diophantine-approximation.md). Số công trình được trích dẫn: 5.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/ModelTheory` (`Syntax.lean`, `Semantics.lean`, `Satisfiability.lean` with `FirstOrder.Language.Theory.isSatisfiable_iff_isFinitelySatisfiable` and the Löwenheim-Skolem theorems `exists_elementaryEmbedding_card_eq`), `Mathlib/Order/BooleanAlgebra`. Mathlib proves compactness through ultraproducts and has no deductive calculus; the proof system of chapters 3 and 6 and the completeness theorem are new work in math3-lean.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
