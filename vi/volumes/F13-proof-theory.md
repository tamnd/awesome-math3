# F13 Lý thuyết chứng minh

Trang này bằng tiếng Anh: [English](../../volumes/F13-proof-theory.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F13

Sau đại học. Trạng thái: đã phát hành. Độ dài: 525 trang.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/f13/) - Tập sách trên trang web, theo từng chương.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/F13-proof-theory-vi.pdf) - Bản tiếng Việt của tập sách trong một tệp PDF, từ bản phát hành mới nhất.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/F13-proof-theory-vi.epub) - Bản tiếng Việt của tập sách dưới dạng sách điện tử, từ bản phát hành mới nhất.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/F13-proof-theory.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/F13-proof-theory.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [F3 Lý thuyết tập hợp](../volumes/F3-set-theory.md), [F5 Tính toán được](../volumes/F5-computability.md), [F7 Lý thuyết kiểu](../volumes/F7-type-theory.md).

Đọc tiếp: [F20 Reverse Mathematics](../volumes/F20-reverse-mathematics.md), [F22 Proof Mining](../volumes/F22-proof-mining.md).

## Vì sao nên đọc

Gödel showed that arithmetic cannot prove its own consistency; Gentzen then measured exactly what it lacks, an induction up to the ordinal $\varepsilon_0$. Proof theory turns proofs into objects you can transform and measure, and from that finds the true strength of a theory, the functions it can prove total, and the bounds hidden in its proofs. It opens F20 and F22.

**Cột mốc.** Gentzen's theorem: Peano arithmetic proves transfinite induction up to each ordinal below $\varepsilon_0$ but not up to $\varepsilon_0$; so PA is consistent relative to that induction, and its provably total functions are those dominated by the fast-growing hierarchy below $\varepsilon_0$.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Proofs and Computations](https://doi.org/10.1017/CBO9781139031905) - Helmut Schwichtenberg và Stanley S. Wainer, 2012, sách, Cambridge University Press. A textbook on proof theory and computability. It treats recursive functions with ordinal bounds, Gödel's theorems, and the provably recursive functions of arithmetic by means of ordinals below epsilon-zero.
- [Proof Theory: The First Step into Impredicativity](https://doi.org/10.1007/978-3-540-69319-2) - Wolfram Pohlers, 2009, sách, Springer. A textbook on ordinal analysis with infinite derivations. It has the ordinal of arithmetic with the boundedness theorem, and goes on to larger ordinals and stronger theories.
- [Metamathematics of First-Order Arithmetic](https://doi.org/10.1007/978-3-662-22156-3) - Petr Hájek và Pavel Pudlák, 1993, sách, Springer. The standard book on the fragments of Peano arithmetic. It treats induction and collection for classes of formulas, partial truth definitions, provably recursive functions and bounded arithmetic.
- **Proof Theory** - Gaisi Takeuti, 1987, sách, North-Holland. A textbook of the sequent calculus. The first chapter has first-order logic, with cut elimination, the midsequent theorem and interpolation by the method of Maehara. The second has the consistency of Peano arithmetic.

## Các chương

### Chương 1. Chương trình Hilbert và những gì còn lại

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f13/hilberts-program/).

Khái niệm chính: chương trình Hilbert, chứng minh hữu hạn luận, số học đệ quy nguyên thủy, mở rộng bảo toàn, sự rút ngắn chứng minh.

- **Grundlagen der Mathematik II** - David Hilbert và Paul Bernays, 1939, sách, Springer. The second volume of the foundations of mathematics. It gives the first full proof of Gödel's second incompleteness theorem, from conditions on the provability predicate.
- [Grundlagen der Mathematik I](https://doi.org/10.1007/978-3-642-86894-8) - David Hilbert và Paul Bernays, 1968, sách, Springer. Second edition of the first volume, which appeared in 1934. It has the finitary point of view and recursive arithmetic without quantifiers.
- [Aspects of Incompleteness](https://doi.org/10.1017/9781316716854) - Per Lindström, 2017, sách, Cambridge University Press. Incompleteness, interpretability, partial conservativity and the length of proofs for theories that contain Peano arithmetic. First published in 1997.
- [Hilbert's Program Then and Now](https://arxiv.org/abs/math/0508572) - Richard Zach, 2007, bài báo (miễn phí), Philosophy of Logic. [doi](https://doi.org/10.1016/B978-044451541-4/50014-2). A survey of the history of the program, of the discussion of the word finitary, and of the work in proof theory that came from it.
- [Über das Unendliche](https://doi.org/10.1007/BF01206605) - David Hilbert, 1926, bài báo, Mathematische Annalen. The printed form of a lecture of 1925. It explains real and ideal statements, compares the infinite with the ideal points of geometry, and asks for a finite proof of consistency.
- [Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I](https://doi.org/10.1007/BF01700692) - Kurt Gödel, 1931, bài báo, Monatshefte für Mathematik und Physik. In German. The paper of the incompleteness theorems. It codes formulas and proofs by numbers, defines the relation "x is a proof of y" in a list of definitions by recursion, and builds a sentence that says of itself that it is not provable.
- [Arithmetization of metamathematics in a general setting](https://doi.org/10.4064/fm-49-1-35-92) - Solomon Feferman, 1960, bài báo, Fundamenta Mathematicae. Studies how the consistency statement of a theory depends on the formula that defines its axioms, and gives a formula for which Peano arithmetic proves the statement.
- [Finitism](https://doi.org/10.2307/2026089) - W. W. Tait, 1981, bài báo, The Journal of Philosophy. Argues that finitary functions are the primitive recursive functions and that finitary proofs are the proofs of primitive recursive arithmetic.

### Chương 2. Khử cắt cho logic bậc nhất và định lý Herbrand

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f13/cuts-and-herbrand/).

Khái niệm chính: phép tính dãy suy diễn một phía, dạng chuẩn phủ định, hạng cắt, định lý Herbrand, dạng chuẩn Herbrand, phép Skolem hóa, định lý dãy suy diễn giữa.

- **Proof Theory** - Gaisi Takeuti, 1987, sách, North-Holland. A textbook of the sequent calculus. The first chapter has first-order logic, with cut elimination, the midsequent theorem and interpolation by the method of Maehara. The second has the consistency of Peano arithmetic.
- [Basic Proof Theory](https://doi.org/10.1017/CBO9781139168717) - A. S. Troelstra và H. Schwichtenberg, 2000, sách, Cambridge University Press. The reference book on the systems of natural deduction, sequent calculi and Hilbert systems and their translations. It names the calculi G1, G2 and G3 with their classical, intuitionistic and minimal variants, proves cut elimination and normalization with bounds on the size, and treats G4ip and interpolation.
- [Mathematical Logic and Computation](https://doi.org/10.1017/9781108778756) - Jeremy Avigad, 2022, sách, Cambridge University Press. A graduate textbook of logic from the side of proofs and computation. It treats cut elimination, the theorem of Herbrand, Skolemization and interpolation for first-order logic.
- [Lower bounds on Herbrand's theorem](https://doi.org/10.1090/S0002-9939-1979-0529224-9) - Richard Statman, 1979, bài báo (miễn phí), Proceedings of the American Mathematical Society. Shows that no function with a fixed number of exponentials bounds the length of a Herbrand disjunction by the length of a proof with cuts.
- [Untersuchungen über das logische Schließen. I](https://doi.org/10.1007/BF01201353) - Gerhard Gentzen, 1935, bài báo, Mathematische Zeitschrift. In German. Natural deduction (the calculi NJ and NK), with rules to introduce and to use each connective and quantifier, and the calculus of sequents (LJ and LK). Gentzen writes the universal quantifier as an upside-down A.
- [Untersuchungen über das logische Schließen. II](https://doi.org/10.1007/BF01201363) - Gerhard Gentzen, 1935, bài báo, Mathematische Zeitschrift. In German. The second part of the paper. It applies the Hauptsatz to prove the consistency of predicate logic, a decision procedure for intuitionistic propositional logic and a sharpened form of the Hauptsatz, and it proves that the calculi of natural deduction, of sequents and of Hilbert style derive the same formulas.
- [Three uses of the Herbrand-Gentzen theorem in relating model theory and proof theory](https://doi.org/10.2307/2963594) - William Craig, 1957, bài báo, Journal of Symbolic Logic. The interpolation theorem for first-order logic, proved from the theorem of Herbrand and Gentzen.
- [Normal derivability in classical logic](https://doi.org/10.1007/BFb0079691) - W. W. Tait, 1968, chương sách, The Syntax and Semantics of Infinitary Languages. The one-sided calculus for finite sets of formulas in which negation is an operation, with cut elimination for finite and for infinite derivations.
- [Proof theory: some applications of cut-elimination](https://doi.org/10.1016/S0049-237X(08)71124-8) - Helmut Schwichtenberg, 1977, chương sách, Handbook of Mathematical Logic. Cut elimination for a one-sided calculus with finite sets of formulas, with bounds on the height, for first-order logic and for arithmetic with the omega-rule, and what follows for the functions that arithmetic proves total.
- [Lower bounds for increasing complexity of derivations after cut elimination](https://doi.org/10.1007/BF01629444) - V. P. Orevkov, 1982, bài báo, Journal of Soviet Mathematics. The English translation of a Russian paper of 1979. A sequence of formulas with short derivations with cuts, for which each derivation without cuts is larger than each fixed tower of exponentials.
- [On Herbrand's theorem](https://doi.org/10.1007/3-540-60178-3_85) - Samuel R. Buss, 1995, chương sách, Logic and Computational Complexity. Surveys several forms of the theorem of Herbrand, proves by cut elimination the form for all formulas, and discusses the thesis of 1930.
- [An introduction to proof theory](https://doi.org/10.1016/S0049-237X(98)80016-5) - Samuel R. Buss, 1998, chương sách, Handbook of Proof Theory. Propositional and first-order proof systems, cut elimination with its bounds, the theorem of Herbrand, interpolation and resolution.
- [Recherches sur la théorie de la démonstration](https://www.numdam.org/item/THESE_1930__110__1_0/) - Jacques Herbrand, 1930, luận án (miễn phí), Université de Paris. In French, 136 pages. Chapter 5 has the theorem that reduces a proof in first-order logic to a proof in propositional logic.

### Chương 3. Hệ ký hiệu số thứ tự đến ε₀

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f13/ordinal-notations/).

Khái niệm chính: hệ ký hiệu số thứ tự, tổng tự nhiên, chuẩn của một ký hiệu số thứ tự, dãy cơ bản, lược đồ quy nạp siêu hạn, thứ tự trên các đa tập.

- [Proofs and Computations](https://doi.org/10.1017/CBO9781139031905) - Helmut Schwichtenberg và Stanley S. Wainer, 2012, sách, Cambridge University Press. A textbook on proof theory and computability. It treats recursive functions with ordinal bounds, Gödel's theorems, and the provably recursive functions of arithmetic by means of ordinals below epsilon-zero.
- [A Uniform Approach to Fundamental Sequences and Hierarchies](https://doi.org/10.1002/malq.19940400212) - Wilfried Buchholz, Adam Cichon và cs., 1994, bài báo, Mathematical Logic Quarterly. Works out hierarchies of functions with ordinal indices from a norm on the ordinals and from fundamental sequences, and compares the two ways.
- [The Realm of Ordinal Analysis](https://doi.org/10.1017/CBO9781107325944.011) - Michael Rathjen, 1999, chương sách, Sets and Proofs. A survey of ordinal analysis. It begins with the ordinal of a theory and with the problem to say which ordinal representation systems are natural.

### Chương 4. Chứng minh của Gentzen về tính phi mâu thuẫn của số học Peano

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f13/gentzen/).

Khái niệm chính: quy tắc ω, phép suy dẫn vô hạn, định lý về tính bị chặn, số thứ tự chứng minh, bước nhảy Gentzen.

- **Proof Theory** - Gaisi Takeuti, 1987, sách, North-Holland. A textbook of the sequent calculus. The first chapter has first-order logic, with cut elimination, the midsequent theorem and interpolation by the method of Maehara. The second has the consistency of Peano arithmetic.
- [Proof Theory: The First Step into Impredicativity](https://doi.org/10.1007/978-3-540-69319-2) - Wolfram Pohlers, 2009, sách, Springer. A textbook on ordinal analysis with infinite derivations. It has the ordinal of arithmetic with the boundedness theorem, and goes on to larger ordinals and stronger theories.
- [Proof theory: some applications of cut-elimination](https://doi.org/10.1016/S0049-237X(08)71124-8) - Helmut Schwichtenberg, 1977, chương sách, Handbook of Mathematical Logic. Cut elimination for a one-sided calculus with finite sets of formulas, with bounds on the height, for first-order logic and for arithmetic with the omega-rule, and what follows for the functions that arithmetic proves total.
- [Explaining Gentzen's consistency proof within infinitary proof theory](https://doi.org/10.1007/3-540-63385-5_29) - Wilfried Buchholz, 1997, chương sách, Computational Logic and Proof Theory. Shows that the reductions of Gentzen's second consistency proof are the cut elimination for infinite derivations with the omega-rule, read through finite names of these derivations.

### Chương 5. Các hàm toàn phần chứng minh được và hệ thống phân cấp tăng nhanh

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f13/provably-total/).

Khái niệm chính: hàm toàn phần chứng minh được, hệ thống phân cấp tăng nhanh, hệ thống phân cấp Hardy, dãy giảm có kiểm soát, nguyên lý phản xạ của một lý thuyết.

- [Proofs and Computations](https://doi.org/10.1017/CBO9781139031905) - Helmut Schwichtenberg và Stanley S. Wainer, 2012, sách, Cambridge University Press. A textbook on proof theory and computability. It treats recursive functions with ordinal bounds, Gödel's theorems, and the provably recursive functions of arithmetic by means of ordinals below epsilon-zero.
- [Provably computable functions and the fast growing hierarchy](https://doi.org/10.1090/conm/065/891248) - Wilfried Buchholz và Stanley S. Wainer, 1987, chương sách, Logic and Combinatorics. Proves by infinite derivations that the provably total functions of Peano arithmetic are those with a bound in the fast-growing hierarchy below epsilon-zero.
- [Hierarchies of provably recursive functions](https://doi.org/10.1016/S0049-237X(98)80018-9) - Matt Fairtlough và Stanley S. Wainer, 1998, chương sách, Handbook of Proof Theory. A survey of the hierarchies of fast-growing functions and of the provably total functions of arithmetic and some stronger theories.

### Chương 6. Các mệnh đề đúng mà số học Peano không chứng minh được

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f13/indp-unprovable/).

Khái niệm chính: kết quả độc lập, trò chơi hydra, tập lớn tương đối, nguyên lý Paris-Harrington.

- [Rapidly growing Ramsey functions](https://doi.org/10.2307/2006985) - Jussi Ketonen và Robert Solovay, 1981, bài báo, Annals of Mathematics. Compares the numbers of the principle of Paris and Harrington with a hierarchy of fast-growing functions below epsilon_0, with combinatorial colourings of ordinals.
- [Accessible independence results for Peano arithmetic](https://doi.org/10.1112/blms/14.4.285) - Laurie Kirby và Jeff Paris, 1982, bài báo, Bulletin of the London Mathematical Society. Proves that the statement that each Goodstein sequence reaches 0 is true but not provable in Peano arithmetic, and gives a game of the hydra with the same property.
- [A short proof of two recently discovered independence results using recursion theoretic methods](https://doi.org/10.1090/S0002-9939-1983-0687646-0) - E. A. Cichon, 1983, bài báo, Proceedings of the American Mathematical Society. Shows with the Hardy hierarchy that Peano arithmetic does not prove that all Goodstein sequences end, and does the same for the game of the hydra.
- [An unprovable Ramsey-type theorem](https://doi.org/10.1090/S0002-9939-1992-1095225-4) - Martin Loebl và Jaroslav Nešetřil, 1992, bài báo, Proceedings of the American Mathematical Society. Gives a short proof that Peano arithmetic does not prove the principle of Paris and Harrington.
- [Goodstein's theorem revisited](https://doi.org/10.1007/978-3-319-10103-3_9) - Michael Rathjen, 2015, chương sách, Gentzen's Centenary: The Quest for Consistency. Tells how Goodstein's paper of 1944 grew out of Gentzen's consistency proof, and gives an elementary proof of the result of Kirby and Paris. A preprint is arXiv 1405.4484.

### Chương 7. Phép diễn giải Dialectica và tính hiện thực hóa được

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f13/dialectica/).

Khái niệm chính: số học Heyting, tính hiện thực hóa được, phép dịch Friedman, nguyên lý Markov, tính hiện thực hóa được cải biên, phép diễn giải Dialectica, phép diễn giải không phản ví dụ.

- [Metamathematical Investigation of Intuitionistic Arithmetic and Analysis](https://doi.org/10.1007/BFb0066739) - Anne S. Troelstra, 1973, sách, Springer. Edited by A. S. Troelstra, with contributions by other authors. The standard reference on realizability, functional interpretations and their models. An appendix by W. A. Howard has the majorizable functionals.
- [Applied Proof Theory: Proof Interpretations and Their Use in Mathematics](https://doi.org/10.1007/978-3-540-77533-1) - Ulrich Kohlenbach, 2008, sách, Springer. The textbook on proof mining. It treats realizability, the functional interpretation and its monotone form, with applications in analysis.
- [Gödel's functional ("Dialectica") interpretation](https://doi.org/10.1016/S0049-237X(98)80020-7) - Jeremy Avigad và Solomon Feferman, 1998, chương sách, Handbook of Proof Theory. A survey of the interpretation, from arithmetic to analysis and to weak theories, with its history.

### Chương 8. Các mảnh của số học

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f13/fragments/).

Khái niệm chính: quy nạp Σₙ, nguyên lý số nhỏ nhất, lược đồ thu thập, phép cắt tự do, phương pháp nhân chứng.

- [Models of Peano Arithmetic](https://doi.org/10.1093/oso/9780198532132.001.0001) - Richard Kaye, 1991, sách, Oxford University Press. A course on the models of first-order Peano arithmetic. It treats the order type of countable nonstandard models, overspill, the arithmetized completeness theorem, Tennenbaum's theorem and the independence results of Paris and Harrington.
- [Metamathematics of First-Order Arithmetic](https://doi.org/10.1007/978-3-662-22156-3) - Petr Hájek và Pavel Pudlák, 1993, sách, Springer. The standard book on the fragments of Peano arithmetic. It treats induction and collection for classes of formulas, partial truth definitions, provably recursive functions and bounded arithmetic.
- [First-order proof theory of arithmetic](https://doi.org/10.1016/S0049-237X(98)80017-7) - Samuel R. Buss, 1998, chương sách, Handbook of Proof Theory. Fragments of arithmetic, their provably total functions by the witnessing method, bounded arithmetic, and the incompleteness theorems.

### Chương 9. Số học bị chặn và thời gian đa thức

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f13/bounded-arithmetic/).

Khái niệm chính: số học bị chặn, định lý Parikh, hàm thăng, đệ quy bị chặn theo ký hiệu, quy nạp đa thức.

- **Bounded Arithmetic** - Samuel R. Buss, 1986, sách, Bibliopolis. The thesis of 1985 with small corrections. It defines the theories S and T of bounded arithmetic and proves the witnessing theorem.
- [Metamathematics of First-Order Arithmetic](https://doi.org/10.1007/978-3-662-22156-3) - Petr Hájek và Pavel Pudlák, 1993, sách, Springer. The standard book on the fragments of Peano arithmetic. It treats induction and collection for classes of formulas, partial truth definitions, provably recursive functions and bounded arithmetic.
- [Bounded Arithmetic, Propositional Logic and Complexity Theory](https://doi.org/10.1017/CBO9780511529948) - Jan Krajíček, 1995, sách, Cambridge University Press. A monograph on the theories of bounded arithmetic, the lengths of propositional proofs and circuits.
- [First-order proof theory of arithmetic](https://doi.org/10.1016/S0049-237X(98)80017-7) - Samuel R. Buss, 1998, chương sách, Handbook of Proof Theory. Fragments of arithmetic, their provably total functions by the witnessing method, bounded arithmetic, and the incompleteness theorems.

### Chương 10. Các hệ con của số học bậc hai

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f13/second-order-arithmetic/).

Khái niệm chính: số học bậc hai, tiên đề nội hàm đệ quy, ω-mô hình, iđêan Turing, tiên đề nội hàm số học, bổ đề König yếu, tập bậc thấp, định lý cơ sở bậc thấp và 1 khái niệm khác.

- [Subsystems of Second Order Arithmetic](https://doi.org/10.1017/CBO9780511581007) - Stephen G. Simpson, 2009, sách, Cambridge University Press. The second edition of the standard book on the five systems, their models and the theorems that are equivalent to them.
- [Reverse Mathematics](https://plato.stanford.edu/entries/reverse-mathematics/) - Benedict Eastaugh, 2024, trang web (miễn phí), Stanford Encyclopedia of Philosophy. First published in 2024. A survey of the five systems, the theorems that are equivalent to them, and the history and the aims of the subject.
- [Proof Theory](https://plato.stanford.edu/entries/proof-theory/) - Michael Rathjen và Wilfried Sieg, 2024, trang web (miễn phí), Stanford Encyclopedia of Philosophy. First published in 2018, revised in 2024. A survey from the programme of Hilbert to ordinal analysis, with the ordinals of the subsystems of second-order arithmetic.

### Chương 11. Tính vị từ và số thứ tự Γ₀

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f13/predicativity/).

Khái niệm chính: hàm Veblen, Γ₀, nguyên lý thứ tự tốt cho một hàm số thứ tự, giải tích phân tầng, tính vị từ, tựa thứ tự tốt, bổ đề Higman, định lý cây Kruskal.

- [Proof Theory](https://doi.org/10.1007/978-3-642-66473-1) - Kurt Schütte, 1977, sách, Springer. Translated from the German by J. N. Crossley. A textbook on proof theory with ordinals, up to predicative analysis and parts beyond it.
- [Proof Theory: The First Step into Impredicativity](https://doi.org/10.1007/978-3-540-69319-2) - Wolfram Pohlers, 2009, sách, Springer. A textbook on ordinal analysis with infinite derivations. It has the ordinal of arithmetic with the boundedness theorem, and goes on to larger ordinals and stronger theories.
- [What's so special about Kruskal's theorem and the ordinal Γ₀? A survey of some results in proof theory](https://www.cis.upenn.edu/~jean/kruskal.pdf) - Jean H. Gallier, 1991, bài báo (miễn phí), Annals of Pure and Applied Logic. [doi](https://doi.org/10.1016/0168-0072(91)90022-E). The address is the copy on the page of the author. A survey of well-quasi-orders, the theorem of Kruskal, the functions of Veblen and the link between them. An erratum is in volume 89 (1997), page 275.
- [The Veblen functions for computability theorists](https://arxiv.org/abs/0910.5442) - Alberto Marcone và Antonio Montalbán, 2011, bài báo (miễn phí), The Journal of Symbolic Logic. [doi](https://doi.org/10.2178/jsl/1305810765). Computes from an order a falling sequence that gives the jump, for the power of omega, for the epsilon numbers and for the functions of Veblen. The statements that these operations keep well-orders are equivalent to known theories.

### Chương 12. Vượt ra ngoài tính vị từ: một phác thảo

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f13/beyond-predicativity/).

Khái niệm chính: định nghĩa quy nạp, lý thuyết một định nghĩa quy nạp, phần đạt tới được, hàm thu gọn số thứ tự, số thứ tự Bachmann-Howard, tiên đề nội hàm Π¹₁.

- [Proof Theory of Constructive Systems: Inductive Types and Univalence](https://arxiv.org/abs/1610.02191) - Michael Rathjen, 2017, chương sách (miễn phí), Feferman on Foundations. [doi](https://doi.org/10.1007/978-3-319-63334-3_14). Compares type theories with and without W-types and univalence to set theories and to systems of second-order arithmetic, and gives their strength.
- [Impredicativity and Trees with Gap Condition: A Second Course on Ordinal Analysis](https://arxiv.org/abs/2204.09321) - Anton Freund, 2022, bản thảo (miễn phí). Lecture notes. They prove with operator controlled derivations that comprehension for Π¹₁ formulas without parameters does not prove the well-ordering of the ordinal of Bachmann and Howard, and apply this to trees with the condition on gaps. The second version is of 10 August 2022.
- [Proof Theory](https://plato.stanford.edu/entries/proof-theory/) - Michael Rathjen và Wilfried Sieg, 2024, trang web (miễn phí), Stanford Encyclopedia of Philosophy. First published in 2018, revised in 2024. A survey from the programme of Hilbert to ordinal analysis, with the ordinals of the subsystems of second-order arithmetic.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Pi^1_1-Comprehension as a Well-Ordering Principle](https://doi.org/10.1016/j.aim.2019.106767) - Anton Freund, 2019, bài báo (miễn phí), Advances in Mathematics. Proves that Pi-1-1 comprehension is equivalent to a well-ordering principle on dilators, the result that the plan of F13 names.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Samuel R. Buss** - Các tập: [F13](../volumes/F13-proof-theory.md), [D14](../volumes/D14-computational-complexity.md). Số công trình được trích dẫn: 5.
- [David Hilbert](https://mathshistory.st-andrews.ac.uk/Biographies/Hilbert/) - 1862 đến 1943, Integral equations, invariant theory and foundations. Studied integral equations and quadratic forms in infinitely many variables, which led to the Hilbert spaces and the spectral theory of the functional analysis volumes. Các tập: [S12](../volumes/S12-geometry-and-transformations.md), [S16](../volumes/S16-euclidean-geometry.md), [S18](../volumes/S18-exponentials-and-logarithms.md), [F5](../volumes/F5-computability.md), [F8](../volumes/F8-model-theory.md), [F13](../volumes/F13-proof-theory.md), [A1](../volumes/A1-linear-algebra.md), [A4](../volumes/A4-rings.md) và 26 tập khác. Số công trình được trích dẫn: 22.
- **Helmut Schwichtenberg** - Các tập: [F7](../volumes/F7-type-theory.md), [F13](../volumes/F13-proof-theory.md). Số công trình được trích dẫn: 5.
- **Michael Rathjen** - Các tập: [F3](../volumes/F3-set-theory.md), [F7](../volumes/F7-type-theory.md), [F13](../volumes/F13-proof-theory.md). Số công trình được trích dẫn: 4.
- **Stanley S. Wainer** - Các tập: [F13](../volumes/F13-proof-theory.md). Số công trình được trích dẫn: 3.
- **Wilfried Buchholz** - Các tập: [F13](../volumes/F13-proof-theory.md). Số công trình được trích dẫn: 3.
- **Anton Freund** - Các tập: [F13](../volumes/F13-proof-theory.md). Số công trình được trích dẫn: 2.
- [Gerhard Gentzen](https://mathshistory.st-andrews.ac.uk/Biographies/Gentzen/) - 1909 đến 1945, Proof theory. Introduced natural deduction and the sequent calculus, and gave a consistency proof for the arithmetic of the natural numbers with induction. Các tập: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F7](../volumes/F7-type-theory.md), [F13](../volumes/F13-proof-theory.md). Số công trình được trích dẫn: 3.
- **Jeremy Avigad** - Các tập: [F4](../volumes/F4-formal-mathematics.md), [F7](../volumes/F7-type-theory.md), [F13](../volumes/F13-proof-theory.md), [F22](../volumes/F22-proof-mining.md), [F24](../volumes/F24-large-scale-formalization.md), [A15](../volumes/A15-finite-group-theory.md), [X13](../volumes/X13-mathematics-and-machine-learning.md). Số công trình được trích dẫn: 6.
- **Paul Bernays** - Các tập: [F5](../volumes/F5-computability.md), [F13](../volumes/F13-proof-theory.md). Số công trình được trích dẫn: 2.
- **Solomon Feferman** - Các tập: [F10](../volumes/F10-topos-theory.md), [F13](../volumes/F13-proof-theory.md), [F22](../volumes/F22-proof-mining.md). Số công trình được trích dẫn: 4.
- **W. W. Tait** - Các tập: [F7](../volumes/F7-type-theory.md), [F13](../volumes/F13-proof-theory.md). Số công trình được trích dẫn: 3.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Reverse Mathematics](https://plato.stanford.edu/entries/reverse-mathematics/) - Benedict Eastaugh, 2024, trang web (miễn phí), Stanford Encyclopedia of Philosophy. First published in 2024. A survey of the five systems, the theorems that are equivalent to them, and the history and the aims of the subject.
- [Proof Theory](https://plato.stanford.edu/entries/proof-theory/) - Michael Rathjen và Wilfried Sieg, 2024, trang web (miễn phí), Stanford Encyclopedia of Philosophy. First published in 2018, revised in 2024. A survey from the programme of Hilbert to ordinal analysis, with the ordinals of the subsystems of second-order arithmetic.
- [Impredicativity and Trees with Gap Condition: A Second Course on Ordinal Analysis](https://arxiv.org/abs/2204.09321) - Anton Freund, 2022, bản thảo (miễn phí). Lecture notes. They prove with operator controlled derivations that comprehension for Π¹₁ formulas without parameters does not prove the well-ordering of the ordinal of Bachmann and Howard, and apply this to trees with the condition on gaps. The second version is of 10 August 2022.

## Nghiên cứu gần đây trong kế hoạch

Kohlenbach's proof mining, which extracts explicit rates from proofs in analysis (F22); the study of well-ordering principles, with Freund's equivalence of $\Pi^1_1$ comprehension with a higher well-ordering principle; ordinal analyses beyond $\Pi^1_1$ comprehension (Rathjen, Arai), still not complete for full second-order arithmetic; lower bounds in proof complexity and their link to bounded arithmetic; the formal termination proof of the hydra game in Mathlib.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/SetTheory/Ordinal` (`CantorNormalForm.lean`, `Veblen.lean`, `FundamentalSequence.lean`, `Notation.lean`), `Mathlib/Logic/Hydra.lean`, `Mathlib/Computability/Primrec`, `Mathlib/Computability/Ackermann.lean`. Sequent calculi and Gentzen's proof are new work in math3-lean.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
