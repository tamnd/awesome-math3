# F1 Chứng minh

Trang này bằng tiếng Anh: [English](../../volumes/F1-proofs.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F1

Đại học, năm 1. Trạng thái: đã phát hành. Độ dài: 363 trang.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/f1/) - Tập sách trên trang web, theo từng chương.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/F1-proofs-vi.pdf) - Bản tiếng Việt của tập sách trong một tệp PDF, từ bản phát hành mới nhất.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/F1-proofs-vi.epub) - Bản tiếng Việt của tập sách dưới dạng sách điện tử, từ bản phát hành mới nhất.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/F1-proofs.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/F1-proofs.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [S24 Tiền giải tích](../volumes/S24-precalculus.md).

Đọc tiếp: [F2 Logic](../volumes/F2-logic.md), [F3 Lý thuyết tập hợp](../volumes/F3-set-theory.md), [F4 Toán học hình thức](../volumes/F4-formal-mathematics.md), [A3 Nhóm](../volumes/A3-groups.md), [N1 Giải tích](../volumes/N1-calculus.md), [T1 Lý thuyết số sơ cấp](../volumes/T1-elementary-number-theory.md), [D1 Toán rời rạc](../volumes/D1-discrete-mathematics.md).

## Vì sao nên đọc

Mọi tập sau của Math 3.0 đều nói bằng ngôn ngữ chứng minh, và tập sách này dạy bạn đọc chứng minh từng dòng một và tự viết chứng minh của mình. Bạn cũng viết những chứng minh ngắn đầu tiên được máy tính kiểm tra, bằng Lean.

**Cột mốc.** Cantor's theorem (no set maps onto its power set) and the Schröder-Bernstein theorem, proved in prose and read in Lean, with the reader able to write a Lean proof of five to ten lines.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Book of Proof](https://richardhammack.github.io/BookOfProof/) - Richard Hammack, 2018, sách (miễn phí), Richard Hammack. Free PDF from the author's site under a Creative Commons license. Chapter 1 treats sets, Chapter 2 logic, Chapters 4 to 6 direct proof, contrapositive proof and proof by contradiction, Chapter 8 proofs about sets, Chapter 11 relations and Chapter 12 functions.
- **How to Prove It: A Structured Approach** - Daniel J. Velleman, 2019, sách, Cambridge University Press. A first course on proofs. Chapter 1 treats sentential logic with truth tables and sets, Chapter 2 quantifiers, Chapter 3 the strategies of proof, Chapter 4 relations and Chapter 5 functions.
- **Naive Set Theory** - Paul R. Halmos, 1960, sách, Van Nostrand. A short course on sets from the axioms, written for the working mathematician. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics; the ISBN is the one of the reprint.
- **An Introduction to the Theory of Numbers** - G. H. Hardy và E. M. Wright, 2008, sách, Oxford University Press. Revised by D. R. Heath-Brown and J. H. Silverman. Chapter 23 proves Kronecker's theorem in one dimension, that for an irrational number t the fractional parts of t, 2t, 3t and so on come arbitrarily close to every number between 0 and 1.
- **The Art of Computer Programming, Volume 2: Seminumerical Algorithms** - Donald E. Knuth, 1997, sách, Addison-Wesley. Section 4.3.2 treats modular arithmetic, the Chinese remainder theorem with its history from Sunzi and Qin Jiushao, and Garner's conversion from residues to mixed-radix digits. Section 4.5.2 treats Euclid's algorithm and its history, and Section 4.5.3 analyses the number of steps, with Lamé's theorem and the average count. Section 4.6.2 factors polynomials over finite fields, with Berlekamp's method, and over the integers, with factors modulo a prime and a bound on the coefficients of a factor.

## Các chương

### Chương 1. Mệnh đề và phép nối

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f1/statements/).

Khái niệm chính: mệnh đề, giá trị chân lý, phép nối, phủ định, hội, tuyển, bảng chân trị, phép kéo theo và 9 khái niệm khác.

- [Formal Logic: or, The Calculus of Inference, Necessary and Probable](https://archive.org/details/formallogicorthe00demouoft) - Augustus De Morgan, 1847, sách (miễn phí), Taylor and Walton. A scan of the first edition. The book states the rules for the negation of a compound term that now carry the name of De Morgan.
- [An Investigation of the Laws of Thought, on Which Are Founded the Mathematical Theories of Logic and Probabilities](https://www.gutenberg.org/ebooks/15114) - George Boole, 1854, sách (miễn phí), Walton and Maberly. Logic as an algebra of symbols, with 1 for the whole and 0 for nothing.
- [Book of Proof](https://richardhammack.github.io/BookOfProof/) - Richard Hammack, 2018, sách (miễn phí), Richard Hammack. Free PDF from the author's site under a Creative Commons license. Chapter 1 treats sets, Chapter 2 logic, Chapters 4 to 6 direct proof, contrapositive proof and proof by contradiction, Chapter 8 proofs about sets, Chapter 11 relations and Chapter 12 functions.
- **How to Prove It: A Structured Approach** - Daniel J. Velleman, 2019, sách, Cambridge University Press. A first course on proofs. Chapter 1 treats sentential logic with truth tables and sets, Chapter 2 quantifiers, Chapter 3 the strategies of proof, Chapter 4 relations and Chapter 5 functions.
- [Introduction to a general theory of elementary propositions](https://doi.org/10.2307/2370324) - Emil L. Post, 1921, bài báo, American Journal of Mathematics. Truth tables as a method, the proof that the tautologies are exactly the provable formulas, and sets of connectives that express all others.
- [A symbolic analysis of relay and switching circuits](https://doi.org/10.1109/T-AIEE.1938.5057767) - Claude E. Shannon, 1938, bài báo, Transactions of the American Institute of Electrical Engineers. Switches in series and in parallel compute "and" and "or", so the algebra of logic designs circuits.
- [Reasoning about a rule](https://doi.org/10.1080/14640746808400161) - Peter C. Wason, 1968, bài báo, Quarterly Journal of Experimental Psychology. The card puzzle with the rule "if a card has a vowel on one side, it has an even number on the other side", and the finding that few people choose the card with the odd number.
- [The Mechanics of Proof](https://hrmacbeth.github.io/math2001/) - Heather Macbeth, 2023, bài giảng (miễn phí). A first course in proofs with each proof written in Lean 4 and Mathlib, next to the proof in words.

### Chương 2. Lượng từ

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f1/quantifiers/).

Khái niệm chính: vị từ, tập chân lý, lượng từ phổ dụng, lượng từ tồn tại, biến ràng buộc, tồn tại duy nhất.

- [Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens](https://archive.org/details/rcin.org.pl.WA35_20448_6464_Begriffsschrift_50430) - Gottlob Frege, 1879, sách (miễn phí), Louis Nebert. In German. The first formal language for logic with implication, negation and quantifiers, and rules of proof for it.
- [Book of Proof](https://richardhammack.github.io/BookOfProof/) - Richard Hammack, 2018, sách (miễn phí), Richard Hammack. Free PDF from the author's site under a Creative Commons license. Chapter 1 treats sets, Chapter 2 logic, Chapters 4 to 6 direct proof, contrapositive proof and proof by contradiction, Chapter 8 proofs about sets, Chapter 11 relations and Chapter 12 functions.
- **A Mathematical Introduction to Logic** - Herbert B. Enderton, 2001, sách, Harcourt/Academic Press. A standard first course in mathematical logic. Chapter 2 treats first-order logic, with formulas, quantifiers and the prenex normal form.
- **How to Prove It: A Structured Approach** - Daniel J. Velleman, 2019, sách, Cambridge University Press. A first course on proofs. Chapter 1 treats sentential logic with truth tables and sets, Chapter 2 quantifiers, Chapter 3 the strategies of proof, Chapter 4 relations and Chapter 5 functions.
- [On the algebra of logic: a contribution to the philosophy of notation](https://doi.org/10.2307/2369451) - Charles S. Peirce, 1885, bài báo, American Journal of Mathematics. Introduces the word "quantifier" and writes the two quantifiers as a sum and a product over all objects, the long "or" and the long "and".
- [Untersuchungen über das logische Schließen. I](https://doi.org/10.1007/BF01201353) - Gerhard Gentzen, 1935, bài báo, Mathematische Zeitschrift. In German. Natural deduction (the calculi NJ and NK), with rules to introduce and to use each connective and quantifier, and the calculus of sequents (LJ and LK). Gentzen writes the universal quantifier as an upside-down A.
- [The Mechanics of Proof](https://hrmacbeth.github.io/math2001/) - Heather Macbeth, 2023, bài giảng (miễn phí). A first course in proofs with each proof written in Lean 4 and Mathlib, next to the proof in words.

### Chương 3. Chứng minh

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f1/proofs/).

Khái niệm chính: tiên đề, định lý, chứng minh, số chẵn, số lẻ, chứng minh trực tiếp, chứng minh bằng phản đảo, chứng minh bằng phản chứng và 4 khái niệm khác.

- [A History of Greek Mathematics, Volume I: From Thales to Euclid](https://archive.org/details/historyofgreekma01heat) - Thomas L. Heath, 1921, sách (miễn phí), Clarendon Press. Scan of the first edition at the Internet Archive. The chapters on Pythagorean arithmetic and geometry tell the discovery of the irrational and quote the passage of Aristotle on odd and even.
- [Book of Proof](https://richardhammack.github.io/BookOfProof/) - Richard Hammack, 2018, sách (miễn phí), Richard Hammack. Free PDF from the author's site under a Creative Commons license. Chapter 1 treats sets, Chapter 2 logic, Chapters 4 to 6 direct proof, contrapositive proof and proof by contradiction, Chapter 8 proofs about sets, Chapter 11 relations and Chapter 12 functions.
- **The New Book of Prime Number Records** - Paulo Ribenboim, 1996, sách, Springer. Third edition. Discusses the polynomial n^2 + n + 41 of Euler and other polynomials with long runs of prime values.
- **How to Prove It: A Structured Approach** - Daniel J. Velleman, 2019, sách, Cambridge University Press. A first course on proofs. Chapter 1 treats sentential logic with truth tables and sets, Chapter 2 quantifiers, Chapter 3 the strategies of proof, Chapter 4 relations and Chapter 5 functions.
- **A simple proof that a power of an irrational number to an irrational exponent may be rational** - Dov Jarden, 1953, bài báo, Scripta Mathematica. A note of one page. The two-case proof with the number sqrt(2) to the power sqrt(2).
- [The Mechanics of Proof](https://hrmacbeth.github.io/math2001/) - Heather Macbeth, 2023, bài giảng (miễn phí). A first course in proofs with each proof written in Lean 4 and Mathlib, next to the proof in words.

### Chương 4. Tập hợp

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f1/sets/).

Khái niệm chính: tập hợp, phần tử, tập rỗng, tập con, tập con thực sự, hợp, giao, rời nhau và 7 khái niệm khác.

- [Book of Proof](https://richardhammack.github.io/BookOfProof/) - Richard Hammack, 2018, sách (miễn phí), Richard Hammack. Free PDF from the author's site under a Creative Commons license. Chapter 1 treats sets, Chapter 2 logic, Chapters 4 to 6 direct proof, contrapositive proof and proof by contradiction, Chapter 8 proofs about sets, Chapter 11 relations and Chapter 12 functions.
- **Naive Set Theory** - Paul R. Halmos, 1960, sách, Van Nostrand. A short course on sets from the axioms, written for the working mathematician. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics; the ISBN is the one of the reprint.
- **From Frege to Gödel: A Source Book in Mathematical Logic, 1879-1931** - Jean van Heijenoort, 1967, sách, Harvard University Press. Edited by van Heijenoort. English translations of the founding papers of logic and set theory, with introductions. Russell's letter to Frege of 1902 and Frege's reply are on pages 124 to 128, and Zermelo's axioms of 1908 on pages 199 to 215.
- **How to Prove It: A Structured Approach** - Daniel J. Velleman, 2019, sách, Cambridge University Press. A first course on proofs. Chapter 1 treats sentential logic with truth tables and sets, Chapter 2 quantifiers, Chapter 3 the strategies of proof, Chapter 4 relations and Chapter 5 functions.
- [On the diagrammatic and mechanical representation of propositions and reasonings](https://doi.org/10.1080/14786448008626877) - John Venn, 1880, bài báo, The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science. Series 5, number 59. The paper that introduced the diagrams of overlapping closed curves that now carry Venn's name.
- [Beiträge zur Begründung der transfiniten Mengenlehre](https://doi.org/10.1007/BF02124929) - Georg Cantor, 1895, bài báo, Mathematische Annalen. In German. The first part of Cantor's last account of his set theory. It opens with his description of a set as a collection of definite and separate objects into a whole.
- [Untersuchungen über die Grundlagen der Mengenlehre I](https://doi.org/10.1007/BF01449999) - Ernst Zermelo, 1908, bài báo, Mathematische Annalen. In German. The first list of axioms for set theory, with the axiom of separation that forms a set only inside a set already given. An English translation is in van Heijenoort's source book.

### Chương 5. Hàm

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f1/functions/).

Khái niệm chính: hàm, tập xác định, tập đích, tập giá trị, đồ thị, ảnh, nghịch ảnh, hàm hợp và 8 khái niệm khác.

- [Book of Proof](https://richardhammack.github.io/BookOfProof/) - Richard Hammack, 2018, sách (miễn phí), Richard Hammack. Free PDF from the author's site under a Creative Commons license. Chapter 1 treats sets, Chapter 2 logic, Chapters 4 to 6 direct proof, contrapositive proof and proof by contradiction, Chapter 8 proofs about sets, Chapter 11 relations and Chapter 12 functions.
- **Naive Set Theory** - Paul R. Halmos, 1960, sách, Van Nostrand. A short course on sets from the axioms, written for the working mathematician. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics; the ISBN is the one of the reprint.
- [The IMO Compendium: A Collection of Problems Suggested for the International Mathematical Olympiads, 1959-2004](https://doi.org/10.1007/0-387-33430-0) - Dušan Djukić, Vladimir Janković và cs., 2006, sách, Springer. The problems of the International Mathematical Olympiads and their shortlists, with solutions. Problem 4 of 1987 asks for a function f from N to N with f(f(n)) = n + 1987.
- **How to Prove It: A Structured Approach** - Daniel J. Velleman, 2019, sách, Cambridge University Press. A first course on proofs. Chapter 1 treats sentential logic with truth tables and sets, Chapter 2 quantifiers, Chapter 3 the strategies of proof, Chapter 4 relations and Chapter 5 functions.
- [Evolution of the Function Concept: A Brief Survey](https://doi.org/10.1080/07468342.1989.11973245) - Israel Kleiner, 1989, bài báo, The College Mathematics Journal. A history of the idea of a function from Leibniz and Euler through Fourier and Dirichlet to the definition by sets.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 6. Quan hệ, quan hệ tương đương và thứ tự

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f1/relations/).

Khái niệm chính: quan hệ, phản xạ, đối xứng, phản đối xứng, bắc cầu, quan hệ tương đương, lớp tương đương, phân hoạch và 10 khái niệm khác.

- [Book of Proof](https://richardhammack.github.io/BookOfProof/) - Richard Hammack, 2018, sách (miễn phí), Richard Hammack. Free PDF from the author's site under a Creative Commons license. Chapter 1 treats sets, Chapter 2 logic, Chapters 4 to 6 direct proof, contrapositive proof and proof by contradiction, Chapter 8 proofs about sets, Chapter 11 relations and Chapter 12 functions.
- **Naive Set Theory** - Paul R. Halmos, 1960, sách, Van Nostrand. A short course on sets from the axioms, written for the working mathematician. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics; the ISBN is the one of the reprint.
- **How to Prove It: A Structured Approach** - Daniel J. Velleman, 2019, sách, Cambridge University Press. A first course on proofs. Chapter 1 treats sentential logic with truth tables and sets, Chapter 2 quantifiers, Chapter 3 the strategies of proof, Chapter 4 relations and Chapter 5 functions.
- [Sur l'extension de l'ordre partiel](https://doi.org/10.4064/fm-16-1-386-389) - Edward Szpilrajn, 1930, bài báo (miễn phí), Fundamenta Mathematicae. The paper that proves that each partial order on a set extends to a total order on the same set. Szpilrajn later wrote under the name Edward Marczewski.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 7. Quy nạp và đệ quy

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f1/induction/).

Khái niệm chính: số tự nhiên, số liền sau, chứng minh bằng quy nạp, bước cơ sở, bước quy nạp, giả thiết quy nạp, quy nạp mạnh, phần tử nhỏ nhất và 8 khái niệm khác.

- **Cours d'analyse de l'École royale polytechnique. Première partie: Analyse algébrique** - Augustin-Louis Cauchy, 1821, sách (miễn phí), Debure. In French. Defines a limit in words, as a value that the successive values of a variable approach as close as one wants, and uses inequalities in its proofs. An English translation by Robert E. Bradley and C. Edward Sandifer appeared with Springer in 2009.
- [Book of Proof](https://richardhammack.github.io/BookOfProof/) - Richard Hammack, 2018, sách (miễn phí), Richard Hammack. Free PDF from the author's site under a Creative Commons license. Chapter 1 treats sets, Chapter 2 logic, Chapters 4 to 6 direct proof, contrapositive proof and proof by contradiction, Chapter 8 proofs about sets, Chapter 11 relations and Chapter 12 functions.
- **From Frege to Gödel: A Source Book in Mathematical Logic, 1879-1931** - Jean van Heijenoort, 1967, sách, Harvard University Press. Edited by van Heijenoort. English translations of the founding papers of logic and set theory, with introductions. Russell's letter to Frege of 1902 and Frege's reply are on pages 124 to 128, and Zermelo's axioms of 1908 on pages 199 to 215.
- **Polyominoes: Puzzles, Patterns, Problems, and Packings** - Solomon W. Golomb, 1994, sách, Princeton University Press. The book that named the polyominoes. It includes the tiling of a board of 2^n by 2^n squares, less one square, by L-trominoes.
- **Concrete Mathematics: A Foundation for Computer Science** - Ronald L. Graham, Donald E. Knuth và cs., 1994, sách, Addison-Wesley. Chapter 1 solves recurrences such as the tower puzzle by guessing a closed form and proving it by induction. Chapter 2 treats sum notation, Chapter 5 the binomial coefficients and Chapter 6 the Fibonacci numbers.
- **Pascal's Arithmetical Triangle: The Story of a Mathematical Idea** - A. W. F. Edwards, 2002, sách, Johns Hopkins University Press. The history of the triangle before and after Pascal, with an account of Pascal's treatise of 1654 and of its proofs by induction.
- [Fibonacci's Liber Abaci: A Translation into Modern English of Leonardo Pisano's Book of Calculation](https://doi.org/10.1007/978-1-4613-0079-3) - Laurence E. Sigler, 2002, sách, Springer. The first full English translation of the Liber Abaci of 1202. The problem of the rabbits is in Chapter 12.
- **How to Prove It: A Structured Approach** - Daniel J. Velleman, 2019, sách, Cambridge University Press. A first course on proofs. Chapter 1 treats sentential logic with truth tables and sets, Chapter 2 quantifiers, Chapter 3 the strategies of proof, Chapter 4 relations and Chapter 5 functions.
- [Johann Carl Friedrich Gauss](https://mathshistory.st-andrews.ac.uk/Biographies/Gauss/) - John J. O'Connor và Edmund F. Robertson, 1996, trang web (miễn phí).
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 8. Số nguyên và phép chia

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f1/integers/).

Khái niệm chính: số nguyên, chia hết, bội, thương, số dư, ước chung, ước chung lớn nhất, thuật toán Euclid và 6 khái niệm khác.

- [Book of Proof](https://richardhammack.github.io/BookOfProof/) - Richard Hammack, 2018, sách (miễn phí), Richard Hammack. Free PDF from the author's site under a Creative Commons license. Chapter 1 treats sets, Chapter 2 logic, Chapters 4 to 6 direct proof, contrapositive proof and proof by contradiction, Chapter 8 proofs about sets, Chapter 11 relations and Chapter 12 functions.
- **The Art of Computer Programming, Volume 2: Seminumerical Algorithms** - Donald E. Knuth, 1997, sách, Addison-Wesley. Section 4.3.2 treats modular arithmetic, the Chinese remainder theorem with its history from Sunzi and Qin Jiushao, and Garner's conversion from residues to mixed-radix digits. Section 4.5.2 treats Euclid's algorithm and its history, and Section 4.5.3 analyses the number of steps, with Lamé's theorem and the average count. Section 4.6.2 factors polynomials over finite fields, with Berlekamp's method, and over the integers, with factors modulo a prime and a bound on the coefficients of a factor.
- **The Diophantine Frobenius Problem** - Jorge L. Ramírez Alfonsín, 2005, sách, Oxford University Press. A survey of the coin problem, the largest amount that cannot be paid with coins of given values; Chapter 1 treats two coins and the formula ab - a - b.
- **An Introduction to the Theory of Numbers** - G. H. Hardy và E. M. Wright, 2008, sách, Oxford University Press. Revised by D. R. Heath-Brown and J. H. Silverman. Chapter 23 proves Kronecker's theorem in one dimension, that for an irrational number t the fractional parts of t, 2t, 3t and so on come arbitrarily close to every number between 0 and 1.
- **How to Prove It: A Structured Approach** - Daniel J. Velleman, 2019, sách, Cambridge University Press. A first course on proofs. Chapter 1 treats sentential logic with truth tables and sets, Chapter 2 quantifiers, Chapter 3 the strategies of proof, Chapter 4 relations and Chapter 5 functions.
- [Origins of the analysis of the Euclidean algorithm](https://doi.org/10.1006/hmat.1994.1031) - Jeffrey Shallit, 1994, bài báo, Historia Mathematica. Traces the bound on the number of steps of Euclid's algorithm through Reynaud, Finck and Lamé, whose paper of 1844 gave the bound with Fibonacci numbers.
- [Euclid's Elements, Book VII](https://mathcs.clarku.edu/~djoyce/java/elements/bookVII/bookVII.html) - David E. Joyce, 1996, trang web (miễn phí), Clark University. A web edition of the Elements; Propositions 1 and 2 of Book VII find the greatest common measure of two numbers by repeated subtraction, which is Euclid's algorithm.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 9. Số nguyên tố và đồng dư

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f1/primes-congruences/).

Khái niệm chính: số nguyên tố, hợp số, sàng Eratosthenes, bổ đề Euclid, phân tích ra thừa số nguyên tố, định lý cơ bản của số học, đồng dư, lớp đồng dư và 7 khái niệm khác.

- **The Art of Computer Programming, Volume 2: Seminumerical Algorithms** - Donald E. Knuth, 1997, sách, Addison-Wesley. Section 4.3.2 treats modular arithmetic, the Chinese remainder theorem with its history from Sunzi and Qin Jiushao, and Garner's conversion from residues to mixed-radix digits. Section 4.5.2 treats Euclid's algorithm and its history, and Section 4.5.3 analyses the number of steps, with Lamé's theorem and the average count. Section 4.6.2 factors polynomials over finite fields, with Berlekamp's method, and over the integers, with factors modulo a prime and a bound on the coefficients of a factor.
- **An Introduction to the Theory of Numbers** - G. H. Hardy và E. M. Wright, 2008, sách, Oxford University Press. Revised by D. R. Heath-Brown and J. H. Silverman. Chapter 23 proves Kronecker's theorem in one dimension, that for an irrational number t the fractional parts of t, 2t, 3t and so on come arbitrarily close to every number between 0 and 1.
- [Mathematics and Its History](https://doi.org/10.1007/978-1-4419-6053-5) - John Stillwell, 2010, sách, Springer.
- [A method for obtaining digital signatures and public-key cryptosystems](https://doi.org/10.1145/359340.359342) - Ronald L. Rivest, Adi Shamir và cs., 1978, bài báo, Communications of the ACM. The paper that introduced RSA, with the proof of correctness from Euler's theorem and a discussion of how to choose the primes.
- [A one-sentence proof that every prime p ≡ 1 (mod 4) is a sum of two squares](https://doi.org/10.2307/2323918) - Don Zagier, 1990, bài báo, The American Mathematical Monthly. Proves Fermat's two squares theorem with one involution on a finite set; the proof goes back to an argument of Heath-Brown.
- [Euclid's Elements, Book IX](https://mathcs.clarku.edu/~djoyce/java/elements/bookIX/bookIX.html) - David E. Joyce, 1996, trang web (miễn phí), Clark University. A web edition of the Elements; Propositions 21 to 24 of Book IX are about sums of even and odd numbers.
- [Euclid's Elements, Book VII](https://mathcs.clarku.edu/~djoyce/java/elements/bookVII/bookVII.html) - David E. Joyce, 1996, trang web (miễn phí), Clark University. A web edition of the Elements; Propositions 1 and 2 of Book VII find the greatest common measure of two numbers by repeated subtraction, which is Euclid's algorithm.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 10. Lực lượng

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f1/cardinality/).

Khái niệm chính: cùng lực lượng, tập hữu hạn, tập vô hạn, lực lượng, nguyên lý chuồng bồ câu, vô hạn đếm được, tập đếm được, tập không đếm được và 2 khái niệm khác.

- [Book of Proof](https://richardhammack.github.io/BookOfProof/) - Richard Hammack, 2018, sách (miễn phí), Richard Hammack. Free PDF from the author's site under a Creative Commons license. Chapter 1 treats sets, Chapter 2 logic, Chapters 4 to 6 direct proof, contrapositive proof and proof by contradiction, Chapter 8 proofs about sets, Chapter 11 relations and Chapter 12 functions.
- **Naive Set Theory** - Paul R. Halmos, 1960, sách, Van Nostrand. A short course on sets from the axioms, written for the working mathematician. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics; the ISBN is the one of the reprint.
- [Proofs from THE BOOK](https://doi.org/10.1007/978-3-662-57265-8) - Martin Aigner và Günter M. Ziegler, 2018, sách, Springer. A collection of short proofs. Chapter 1 gives six proofs of the infinity of the primes, among them Erdős's counting proof that the sum of the reciprocals of the primes diverges. Chapter 11 proves the Sylvester-Gallai theorem by Kelly's argument, together with the theorem of de Bruijn and Erdős on the number of lines.
- **How to Prove It: A Structured Approach** - Daniel J. Velleman, 2019, sách, Cambridge University Press. A first course on proofs. Chapter 1 treats sentential logic with truth tables and sets, Chapter 2 quantifiers, Chapter 3 the strategies of proof, Chapter 4 relations and Chapter 5 functions.
- [The consistency of the axiom of choice and of the generalized continuum-hypothesis](https://doi.org/10.1073/pnas.24.12.556) - Kurt Gödel, 1938, bài báo (miễn phí), Proceedings of the National Academy of Sciences of the United States of America. Announces that the axiom of choice and the continuum hypothesis cannot be refuted from the other axioms of set theory, if these are consistent.
- [The independence of the continuum hypothesis](https://doi.org/10.1073/pnas.50.6.1143) - Paul J. Cohen, 1963, bài báo (miễn phí), Proceedings of the National Academy of Sciences of the United States of America. Introduces forcing and shows that the continuum hypothesis cannot be proved from the axioms of set theory with the axiom of choice. A second part followed in 1964.
- [Ueber eine Eigenschaft des Inbegriffes aller reellen algebraischen Zahlen](https://doi.org/10.1515/crll.1874.77.258) - Georg Cantor, 1874, bài báo, Journal für die reine und angewandte Mathematik. In German. Proves that the algebraic numbers are countable and, by nested intervals, that the real numbers are not.
- [Ein Beitrag zur Mannigfaltigkeitslehre](https://doi.org/10.1515/crll.1878.84.242) - Georg Cantor, 1878, bài báo, Journal für die reine und angewandte Mathematik. In German. Defines sets of the same power (equinumerous sets), proves that a square and a segment have equally many points, and states the continuum hypothesis.
- **Ueber eine elementare Frage der Mannigfaltigkeitslehre** - Georg Cantor, 1891, bài báo, Jahresbericht der Deutschen Mathematiker-Vereinigung. In German. The diagonal argument, for sequences of two letters, and the proof that the set of functions from a set to two values is larger than the set. An English translation is in Ewald's source book From Kant to Hilbert, volume 2.
- [Beweis, daß jede Menge wohlgeordnet werden kann](https://doi.org/10.1007/BF01445300) - Ernst Zermelo, 1904, bài báo, Mathematische Annalen. In German. States the axiom of choice and uses it to prove that each set can be well ordered. An English translation is in van Heijenoort's source book.
- [Recounting the rationals](https://doi.org/10.2307/2589182) - Neil Calkin và Herbert S. Wilf, 2000, bài báo, The American Mathematical Monthly. The Calkin-Wilf tree, which lists each positive rational number exactly once, with no test for lowest terms.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 11. Từ ℕ đến ℚ

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f1/n-to-q/).

Khái niệm chính: hệ Peano, định lý đệ quy.

- [Stetigkeit und irrationale Zahlen](https://www.gutenberg.org/ebooks/21016) - Richard Dedekind, 1872, sách (miễn phí), Vieweg. In German. The English translation by Wooster W. Beman, Continuity and Irrational Numbers, is the first essay of Essays on the Theory of Numbers (1901), free at Project Gutenberg.
- [Was sind und was sollen die Zahlen?](https://www.gutenberg.org/ebooks/21016) - Richard Dedekind, 1888, sách (miễn phí), Vieweg. In German. Defines simply infinite systems, which are the Peano systems of F1 Chapter 11, proves the recursion theorem, and proves that any two such systems are isomorphic. The English translation by Wooster W. Beman, The Nature and Meaning of Numbers, is the second essay of Essays on the Theory of Numbers (1901), free at Project Gutenberg.
- [Book of Proof](https://richardhammack.github.io/BookOfProof/) - Richard Hammack, 2018, sách (miễn phí), Richard Hammack. Free PDF from the author's site under a Creative Commons license. Chapter 1 treats sets, Chapter 2 logic, Chapters 4 to 6 direct proof, contrapositive proof and proof by contradiction, Chapter 8 proofs about sets, Chapter 11 relations and Chapter 12 functions.
- **Grundlagen der Analysis** - Edmund Landau, 1930, sách, Akademische Verlagsgesellschaft. In German. Builds the natural, rational, real and complex numbers from the Peano axioms, with every step proved. The ISBN is that of the English translation by F. Steinhardt, Foundations of Analysis, AMS Chelsea Publishing.
- **Naive Set Theory** - Paul R. Halmos, 1960, sách, Van Nostrand. A short course on sets from the axioms, written for the working mathematician. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics; the ISBN is the one of the reprint.
- [Analysis I](https://doi.org/10.1007/978-981-10-1789-6) - Terence Tao, 2016, sách, Springer. Chapters 2, 4 and 5 build the natural numbers from the Peano axioms, then the integers, the rationals and the reals, with many exercises.
- **How to Prove It: A Structured Approach** - Daniel J. Velleman, 2019, sách, Cambridge University Press. A first course on proofs. Chapter 1 treats sentential logic with truth tables and sets, Chapter 2 quantifiers, Chapter 3 the strategies of proof, Chapter 4 relations and Chapter 5 functions.
- **The principles of arithmetic, presented by a new method** - Giuseppe Peano, chương sách. The English translation of Arithmetices principia, nova methodo exposita (Turin, Fratres Bocca, 1889), in which Peano states his axioms for the natural numbers in a new logical notation.
- [Natural Number Game](https://adam.math.hhu.de/#/g/leanprover-community/nng4) - Kevin Buzzard và Mohammad Pedramfar, 2023, trang web (miễn phí), Lean Game Server, Heinrich Heine University Düsseldorf. A game in the browser that builds the natural numbers in Lean 4 from zero and successor, and proves the rules of addition, multiplication and order with a few tactics.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

### Chương 12. Đọc và viết chứng minh, với Lean

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/f1/lean-proofs/).

Khái niệm chính: tactic.

- [Book of Proof](https://richardhammack.github.io/BookOfProof/) - Richard Hammack, 2018, sách (miễn phí), Richard Hammack. Free PDF from the author's site under a Creative Commons license. Chapter 1 treats sets, Chapter 2 logic, Chapters 4 to 6 direct proof, contrapositive proof and proof by contradiction, Chapter 8 proofs about sets, Chapter 11 relations and Chapter 12 functions.
- **How to Solve It: A New Aspect of Mathematical Method** - George Polya, 2014, sách, Princeton University Press. With a foreword by John H. Conway. The first edition appeared in 1945.
- **How to Prove It: A Structured Approach** - Daniel J. Velleman, 2019, sách, Cambridge University Press. A first course on proofs. Chapter 1 treats sentential logic with truth tables and sets, Chapter 2 quantifiers, Chapter 3 the strategies of proof, Chapter 4 relations and Chapter 5 functions.
- [How to write a proof](https://lamport.azurewebsites.net/pubs/lamport-how-to-write.pdf) - Leslie Lamport, 1995, bài báo (miễn phí), The American Mathematical Monthly. [doi](https://doi.org/10.1080/00029890.1995.12004627). Structured proofs, in which each step is numbered and has its own short proof, so that a reader can check each step and see the plan.
- [Formal proof, the four-color theorem](https://www.ams.org/notices/200811/tx081101382p.pdf) - Georges Gonthier, 2008, bài báo (miễn phí), Notices of the American Mathematical Society. An account of the proof of the four color theorem checked from end to end in the Coq proof assistant, including the combinatorial model of planar maps that replaces the topology of the plane.
- [A formal proof of the Kepler conjecture](https://doi.org/10.1017/fmp.2017.1) - Thomas Hales, Mark Adams và cs., 2017, bài báo (miễn phí), Forum of Mathematics, Pi. The Flyspeck project, which checked Hales's proof of 1998 on the packing of spheres with the proof assistants HOL Light and Isabelle.
- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, bài báo (miễn phí), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura và Sebastian Ullrich, 2021, chương sách (miễn phí), Automated Deduction, CADE 28. The design of Lean 4.
- [Euclid's Elements, Book IX](https://mathcs.clarku.edu/~djoyce/java/elements/bookIX/bookIX.html) - David E. Joyce, 1996, trang web (miễn phí), Clark University. A web edition of the Elements; Propositions 21 to 24 of Book IX are about sums of even and odd numbers.
- [Natural Number Game](https://adam.math.hhu.de/#/g/leanprover-community/nng4) - Kevin Buzzard và Mohammad Pedramfar, 2023, trang web (miễn phí), Lean Game Server, Heinrich Heine University Düsseldorf. A game in the browser that builds the natural numbers in Lean 4 from zero and successor, and proves the rules of addition, multiplication and order with a few tactics.
- [The Mechanics of Proof](https://hrmacbeth.github.io/math2001/) - Heather Macbeth, 2023, bài giảng (miễn phí). A first course in proofs with each proof written in Lean 4 and Mathlib, next to the proof in words.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).

## Khóa học

- [Math 2001 The Mechanics of Proof](https://hrmacbeth.github.io/math2001/) - Fordham University, Heather Macbeth, sách, mã nguồn, bài tập (miễn phí). Online book with exercises and paired Lean code, written for Fordham's Math 2001, that teaches proofs by calculation, logic, parity, induction, number theory, functions, sets and relations on paper and in Lean.
- [6.042J Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) - MIT OpenCourseWare, Albert R. Meyer và Adam Chlipala, Spring 2015, sách, đề thi, bài giảng, bài tập, video (miễn phí). Video lectures, an open textbook, problem sets and exams on propositions, quantifiers, proof methods, sets, functions, relations, induction, modular arithmetic and infinite sets.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [Georg Cantor](https://mathshistory.st-andrews.ac.uk/Biographies/Cantor/) - 1845 đến 1918, Set theory and real analysis. Founded set theory, proved that the rational and algebraic numbers are countable but the real numbers are not, and built the transfinite ordinal and cardinal numbers. Các tập: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F4](../volumes/F4-formal-mathematics.md), [A5](../volumes/A5-galois-theory.md), [N1](../volumes/N1-calculus.md), [N3](../volumes/N3-real-analysis.md), [N6](../volumes/N6-measure.md) và 3 tập khác. Số công trình được trích dẫn: 9.
- [Ernst Zermelo](https://mathshistory.st-andrews.ac.uk/Biographies/Zermelo/) - 1871 đến 1953, Set theory. Used the axiom of choice to prove that every set can be well ordered, and in 1908 published the first axioms of set theory, which Skolem and Fraenkel later improved. Các tập: [F1](../volumes/F1-proofs.md), [F3](../volumes/F3-set-theory.md), [F9](../volumes/F9-forcing.md), [N16](../volumes/N16-ergodic-theory.md), [D11](../volumes/D11-olympiad-combinatorics.md). Số công trình được trích dẫn: 6.
- [Richard Dedekind](https://mathshistory.st-andrews.ac.uk/Biographies/Dedekind/) - 1831 đến 1916, Algebraic number theory and the foundations of the numbers. Defined ideals, the ring of integers of a number field and the different, and built the real numbers from cuts of the rationals. Các tập: [S12](../volumes/S12-geometry-and-transformations.md), [S16](../volumes/S16-euclidean-geometry.md), [S18](../volumes/S18-exponentials-and-logarithms.md), [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F5](../volumes/F5-computability.md), [A4](../volumes/A4-rings.md) và 9 tập khác. Số công trình được trích dẫn: 10.
- [Don Zagier](https://people.mpim-bonn.mpg.de/zagier/) - Sinh năm 1951, Number theory and modular forms. Proved with Gross the formula for Heegner points and derivatives of L-series, gave a one sentence proof of the two squares theorem, and wrote up Newman's short proof of the prime number theorem. Các tập: [F1](../volumes/F1-proofs.md), [T1](../volumes/T1-elementary-number-theory.md), [T3](../volumes/T3-analytic-number-theory.md), [T4](../volumes/T4-elliptic-curves.md), [T22](../volumes/T22-transcendence-and-periods.md). Số công trình được trích dẫn: 4.
- [Emil L. Post](https://mathshistory.st-andrews.ac.uk/Biographies/Post/) - 1897 đến 1954, Logic and computability. Proved propositional logic complete with truth tables, proposed a machine model of computation in 1936, studied recursively enumerable sets and degrees of unsolvability, and showed the word problem for semigroups unsolvable. Các tập: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F5](../volumes/F5-computability.md). Số công trình được trích dẫn: 7.
- [Georges Gonthier](https://en.wikipedia.org/wiki/Georges_Gonthier) - Formal proof. Led the formal proofs in Coq of the four colour theorem and of the Feit-Thompson odd order theorem. Các tập: [F1](../volumes/F1-proofs.md), [F4](../volumes/F4-formal-mathematics.md), [D1](../volumes/D1-discrete-mathematics.md), [D3](../volumes/D3-graph-theory.md). Số công trình được trích dẫn: 3.
- [Gerhard Gentzen](https://mathshistory.st-andrews.ac.uk/Biographies/Gentzen/) - 1909 đến 1945, Proof theory. Introduced natural deduction and the sequent calculus, and gave a consistency proof for the arithmetic of the natural numbers with induction. Các tập: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F7](../volumes/F7-type-theory.md), [F13](../volumes/F13-proof-theory.md). Số công trình được trích dẫn: 3.
- [Israel Kleiner](https://www.yorku.ca/yfile/2025/02/07/passings-professor-emeritus-isreal-kleiner/) - History of mathematics. Wrote A History of Abstract Algebra and short surveys of the history of groups, rings and the concept of function, which the volumes use for their historical notes. Các tập: [S12](../volumes/S12-geometry-and-transformations.md), [S17](../volumes/S17-functions-and-graphs.md), [S24](../volumes/S24-precalculus.md), [F1](../volumes/F1-proofs.md), [A3](../volumes/A3-groups.md), [A4](../volumes/A4-rings.md), [A5](../volumes/A5-galois-theory.md). Số công trình được trích dẫn: 4.
- [Kurt Gödel](https://mathshistory.st-andrews.ac.uk/Biographies/Godel/) - 1906 đến 1978, Logic and set theory. Proved the completeness of first-order logic and the incompleteness of arithmetic, and showed that the axiom of choice and the generalized continuum hypothesis are consistent with the other axioms of set theory. Các tập: [F1](../volumes/F1-proofs.md), [F2](../volumes/F2-logic.md), [F3](../volumes/F3-set-theory.md), [F5](../volumes/F5-computability.md), [F7](../volumes/F7-type-theory.md), [F8](../volumes/F8-model-theory.md), [F9](../volumes/F9-forcing.md), [F13](../volumes/F13-proof-theory.md). Số công trình được trích dẫn: 7.
- [Leonardo de Moura](https://leodemoura.github.io/) - Sinh năm 1971, Automated reasoning and theorem proving. Created the Lean theorem prover and the Z3 solver, and co-wrote the Lean system papers and Theorem Proving in Lean 4 that the formal mathematics volumes use. Các tập: [F1](../volumes/F1-proofs.md), [F3](../volumes/F3-set-theory.md), [F4](../volumes/F4-formal-mathematics.md), [F7](../volumes/F7-type-theory.md). Số công trình được trích dẫn: 3.
- [Paul J. Cohen](https://mathshistory.st-andrews.ac.uk/Biographies/Cohen/) - 1934 đến 2007, Set theory. Invented forcing and used it to prove that the axiom of choice and the continuum hypothesis are independent of the other axioms of set theory, work for which he received a Fields Medal. Các tập: [F1](../volumes/F1-proofs.md), [F3](../volumes/F3-set-theory.md), [F9](../volumes/F9-forcing.md). Số công trình được trích dẫn: 3.
- [Donald E. Knuth](https://www-cs-faculty.stanford.edu/~knuth/) - Sinh năm 1938, Analysis of algorithms and combinatorics. Wrote The Art of Computer Programming and, with Graham and Patashnik, Concrete Mathematics; D1, D2 and D12 use these books, his string matching algorithm with Morris and Pratt, and his meanings of O, Omega and Theta. Các tập: [S17](../volumes/S17-functions-and-graphs.md), [S20](../volumes/S20-sequences-and-series.md), [S21](../volumes/S21-counting-and-probability.md), [S24](../volumes/S24-precalculus.md), [F1](../volumes/F1-proofs.md), [F5](../volumes/F5-computability.md), [A4](../volumes/A4-rings.md), [N1](../volumes/N1-calculus.md) và 12 tập khác. Số công trình được trích dẫn: 10.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith).
- [Natural Number Game](https://adam.math.hhu.de/#/g/leanprover-community/nng4) - Kevin Buzzard và Mohammad Pedramfar, 2023, trang web (miễn phí), Lean Game Server, Heinrich Heine University Düsseldorf. A game in the browser that builds the natural numbers in Lean 4 from zero and successor, and proves the rules of addition, multiplication and order with a few tactics.
- [The Mechanics of Proof](https://hrmacbeth.github.io/math2001/) - Heather Macbeth, 2023, bài giảng (miễn phí). A first course in proofs with each proof written in Lean 4 and Mathlib, next to the proof in words.
- [The Lean 4 theorem prover and programming language](https://doi.org/10.1007/978-3-030-79876-5_37) - Leonardo de Moura và Sebastian Ullrich, 2021, chương sách (miễn phí), Automated Deduction, CADE 28. The design of Lean 4.
- [The Lean mathematical library](https://doi.org/10.1145/3372885.3373824) - The mathlib Community, 2020, bài báo (miễn phí), Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020). The design of Mathlib, its type classes and its conventions for names.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Logic`, `Mathlib/Order`, `Mathlib/Data/Set`, `Mathlib/SetTheory/Cardinal`; the Mathlib names of each chapter are in 05_year_one.md.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `185b47e`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.62. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
