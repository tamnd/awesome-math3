# A2 Đại số tuyến tính nâng cao

Trang này bằng tiếng Anh: [English](../../volumes/A2-advanced-linear-algebra.md).

[Awesome Math 3.0](../README.md) / [Đại số](../shelves/A-algebra.md) / A2

Đại học, năm 1. Trạng thái: đã phát hành. Độ dài: 450 trang.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/a2/) - Tập sách trên trang web, theo từng chương.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/A2-advanced-linear-algebra-vi.pdf) - Bản tiếng Việt của tập sách trong một tệp PDF, từ bản phát hành mới nhất.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/A2-advanced-linear-algebra-vi.epub) - Bản tiếng Việt của tập sách dưới dạng sách điện tử, từ bản phát hành mới nhất.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/A2-advanced-linear-algebra.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/A2-advanced-linear-algebra.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [A1 Đại số tuyến tính](../volumes/A1-linear-algebra.md), [N1 Giải tích](../volumes/N1-calculus.md).

Đọc tiếp: [A4 Vành](../volumes/A4-rings.md), [A6 Môđun](../volumes/A6-modules.md), [A17 Giải tích ma trận](../volumes/A17-matrix-analysis.md), [N4 Phương trình vi phân thường](../volumes/N4-ordinary-differential-equations.md), [N7 Giải tích hàm](../volumes/N7-functional-analysis.md), [G2 Hình học cổ điển](../volumes/G2-classical-geometry.md), [G3 Đường cong và mặt](../volumes/G3-curves-and-surfaces.md), [G4 Đa tạp](../volumes/G4-manifolds.md), [P2 Thống kê](../volumes/P2-statistics.md), [C1 Giải tích số](../volumes/C1-numerical-analysis.md), [C4 Tối ưu hóa](../volumes/C4-optimization.md).

## Vì sao nên đọc

A1 works with matrices of real numbers. This volume works with any vector space over any field and asks what form a linear map takes in a good basis. You learn the canonical forms, the forms that measure length and angle, and the inequalities that control eigenvalues in numerical work.

**Cột mốc.** The Jordan normal form of a linear operator over an algebraically closed field, derived from the structure of finitely generated modules over F[x].

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Advanced Linear Algebra](https://doi.org/10.1007/978-0-387-72831-5) - Steven Roman, 2008, sách, Springer. Vector spaces over any field from the start; Chapter 1 treats subspaces, sums and direct sums.
- [Linear Algebra Done Right](https://linear.axler.net/) - Sheldon Axler, 2024, sách (miễn phí), Springer. [doi](https://doi.org/10.1007/978-3-031-41026-0). Free PDF from the author's site under CC BY-NC.
- [Matrix Analysis](https://doi.org/10.1017/CBO9781139020411) - Roger A. Horn và Charles R. Johnson, 2013, sách, Cambridge University Press. Section 0.4 collects the facts on rank, among them the inequality of Sylvester for the rank of a product.
- [Finite-Dimensional Vector Spaces](https://doi.org/10.1007/978-1-4612-6387-6) - Paul R. Halmos, 1958, sách, Van Nostrand. The book that made the abstract finite-dimensional vector space the standard course; Sections 5 to 8 treat independence, bases and dimension. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics.
- [Algebra](https://doi.org/10.1007/978-1-4613-0041-0) - Serge Lang, 2002, sách, Springer. Revised third edition. Chapter XIV treats one endomorphism through modules over a polynomial ring, with the Cayley-Hamilton theorem over a commutative ring. Chapter XVI treats the tensor product of modules by its universal property, with extension of the base ring.

## Các chương

### Chương 1. Không gian vectơ trên một trường

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/a2/vector-spaces/).

Khái niệm chính: đặc số, trường nguyên tố, họ độc lập tuyến tính, xích, bổ đề Zorn, cơ sở Hamel, vô hạn chiều, không gian các ánh xạ tuyến tính và 2 khái niệm khác.

- [Grundzüge der Mengenlehre](https://archive.org/details/grundzgedermen00hausuoft) - Felix Hausdorff, 1914, sách (miễn phí), Veit & Comp.. In German. The first book on set theory and general topology; it defines a topological space by the axioms of its neighbourhoods.
- [Linear Algebra Done Right](https://linear.axler.net/) - Sheldon Axler, 2024, sách (miễn phí), Springer. [doi](https://doi.org/10.1007/978-3-031-41026-0). Free PDF from the author's site under CC BY-NC.
- [Finite-Dimensional Vector Spaces](https://doi.org/10.1007/978-1-4612-6387-6) - Paul R. Halmos, 1958, sách, Van Nostrand. The book that made the abstract finite-dimensional vector space the standard course; Sections 5 to 8 treat independence, bases and dimension. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics.
- [Zermelo's Axiom of Choice: Its Origins, Development, and Influence](https://doi.org/10.1007/978-1-4613-9478-5) - Gregory H. Moore, 1982, sách, Springer. The history of the axiom of choice, with the uses of bases of the reals over the rationals and the maximum principles of Hausdorff, Kuratowski and Zorn.
- [Finite Fields](https://doi.org/10.1017/CBO9780511525926) - Rudolf Lidl và Harald Niederreiter, 1997, sách, Cambridge University Press. The standard reference on finite fields; Chapter 2 builds the fields with p^n elements and proves that they are the only finite fields. Chapter 3 counts the irreducible polynomials of each degree, and Chapter 4 factors polynomials over finite fields.
- [Advanced Linear Algebra](https://doi.org/10.1007/978-0-387-72831-5) - Steven Roman, 2008, sách, Springer. Vector spaces over any field from the start; Chapter 1 treats subspaces, sums and direct sums.
- [Enumerative Combinatorics, Volume 1](https://math.mit.edu/~rstan/ec/) - Richard P. Stanley, 2012, sách, Cambridge University Press. The standard graduate text on counting. Chapter 1 has the basic methods, the twelvefold way and many exercises; Chapter 4 counts the matrices with given row and column sums. Chapter 3 treats posets and the Möbius function, and its Exercise 3.96 with the solution gives the permutation of a geometric lattice and the inequalities of Dowling and Wilson.
- [Proofs from THE BOOK](https://doi.org/10.1007/978-3-662-57265-8) - Martin Aigner và Günter M. Ziegler, 2018, sách, Springer. A collection of short proofs. Chapter 1 gives six proofs of the infinity of the primes, among them Erdős's counting proof that the sum of the reciprocals of the primes diverges. Chapter 11 proves the Sylvester-Gallai theorem by Kelly's argument, together with the theorem of de Bruijn and Erdős on the number of lines.
- [A remark on method in transfinite algebra](https://doi.org/10.1090/S0002-9904-1935-06166-X) - Max Zorn, 1935, bài báo (miễn phí), Bulletin of the American Mathematical Society. Four pages that propose a maximum principle in place of well-ordering for proofs in algebra; the principle is now called Zorn's lemma.
- [Eine Basis aller Zahlen und die unstetigen Lösungen der Funktionalgleichung: f(x+y) = f(x) + f(y)](https://doi.org/10.1007/BF01457624) - Georg Hamel, 1905, bài báo, Mathematische Annalen. In German. Uses a well-ordering of the real numbers to build a basis of the reals over the rationals, and with it additive functions that are not continuous.
- [Algebraische Theorie der Körper](https://doi.org/10.1515/crll.1910.137.167) - Ernst Steinitz, 1910, bài báo, Journal für die reine und angewandte Mathematik. In German. The first abstract theory of fields, with the characteristic, the prime field and the degree of an extension.

### Chương 2. Không gian thương

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/a2/quotients/).

Khái niệm chính: lớp kề, không gian thương, ánh xạ thương, đối chiều, dãy khớp, dãy khớp ngắn.

- [Linear Algebra Done Right](https://linear.axler.net/) - Sheldon Axler, 2024, sách (miễn phí), Springer. [doi](https://doi.org/10.1007/978-3-031-41026-0). Free PDF from the author's site under CC BY-NC.
- [Finite-Dimensional Vector Spaces](https://doi.org/10.1007/978-1-4612-6387-6) - Paul R. Halmos, 1958, sách, Van Nostrand. The book that made the abstract finite-dimensional vector space the standard course; Sections 5 to 8 treat independence, bases and dimension. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics.
- [Advanced Linear Algebra](https://doi.org/10.1007/978-0-387-72831-5) - Steven Roman, 2008, sách, Springer. Vector spaces over any field from the start; Chapter 1 treats subspaces, sums and direct sums.
- [Abstrakter Aufbau der Idealtheorie in algebraischen Zahl- und Funktionenkörpern](https://doi.org/10.1007/BF01209152) - Emmy Noether, 1927, bài báo, Mathematische Annalen. Builds the theory of ideals from axioms on modules; the isomorphism theorems for modules are stated and used in their general form.
- [Exact homomorphism sequences in homology theory](https://doi.org/10.2307/1969135) - J. L. Kelley và Everett Pitcher, 1947, bài báo, Annals of Mathematics. Introduces the name exact sequence and uses such sequences as a working tool of homology theory.
- [Error detecting and error correcting codes](https://doi.org/10.1002/j.1538-7305.1950.tb00463.x) - Richard W. Hamming, 1950, bài báo, Bell System Technical Journal. Introduces the code of length 7 with 4 data bits that corrects one error, with the check bits at the places 1, 2 and 4.

### Chương 3. Đối ngẫu

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/a2/duality/).

Khái niệm chính: phiếm hàm tuyến tính, không gian đối ngẫu, cơ sở đối ngẫu, không gian song đối ngẫu, linh hóa tử, ánh xạ đối ngẫu, cơ sở Lagrange.

- [Linear Algebra Done Right](https://linear.axler.net/) - Sheldon Axler, 2024, sách (miễn phí), Springer. [doi](https://doi.org/10.1007/978-3-031-41026-0). Free PDF from the author's site under CC BY-NC.
- [Finite-Dimensional Vector Spaces](https://doi.org/10.1007/978-1-4612-6387-6) - Paul R. Halmos, 1958, sách, Van Nostrand. The book that made the abstract finite-dimensional vector space the standard course; Sections 5 to 8 treat independence, bases and dimension. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics.
- **Linear Algebra** - Kenneth Hoffman và Ray Kunze, 1971, sách, Prentice-Hall. Chapter 5 defines the determinant as the unique alternating n-linear function with value 1 on the identity, as this book does.
- [Algebra](https://doi.org/10.1007/978-1-4613-0041-0) - Serge Lang, 2002, sách, Springer. Revised third edition. Chapter XIV treats one endomorphism through modules over a polynomial ring, with the Cayley-Hamilton theorem over a commutative ring. Chapter XVI treats the tensor product of modules by its universal property, with extension of the base ring.
- [Advanced Linear Algebra](https://doi.org/10.1007/978-0-387-72831-5) - Steven Roman, 2008, sách, Springer. Vector spaces over any field from the start; Chapter 1 treats subspaces, sums and direct sums.
- [Problems concerning interpolations](https://doi.org/10.1098/rstl.1779.0008) - Edward Waring, 1779, bài báo (miễn phí), Philosophical Transactions of the Royal Society of London. Gives the polynomial through given points as a sum of products of the form (x - a)(x - b) ... over their values at the nodes, the formula later named after Lagrange.

### Chương 4. Tổng trực tiếp và không gian con bất biến

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/a2/invariant-subspaces/).

Khái niệm chính: tổng trực tiếp của các không gian con, tổng trực tiếp ngoài, phần bù, phép chiếu, không gian con bất biến, thu hẹp, toán tử thương, cờ và 1 khái niệm khác.

- **Die lineale Ausdehnungslehre, ein neuer Zweig der Mathematik** - Hermann Grassmann, 1844, sách (miễn phí), Otto Wigand, Leipzig. In German. The first theory of quantities of many dimensions built from sums and multiples. Lloyd C. Kannenberg translated it into English as A New Branch of Mathematics (Open Court, 1995).
- [Linear Algebra Done Right](https://linear.axler.net/) - Sheldon Axler, 2024, sách (miễn phí), Springer. [doi](https://doi.org/10.1007/978-3-031-41026-0). Free PDF from the author's site under CC BY-NC.
- [Linear Algebra Done Wrong](https://sites.google.com/a/brown.edu/sergei-treil-homepage/linear-algebra-done-wrong) - Sergei Treil, 2026, sách (miễn phí), Brown University. The version of August 31, 2026, a free PDF under the license CC BY-NC-ND 3.0. Chapter 1 treats linear maps, their matrices and isomorphisms; Chapter 2 treats rank and the change of coordinates.
- [Finite-Dimensional Vector Spaces](https://doi.org/10.1007/978-1-4612-6387-6) - Paul R. Halmos, 1958, sách, Van Nostrand. The book that made the abstract finite-dimensional vector space the standard course; Sections 5 to 8 treat independence, bases and dimension. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics.
- **Linear Algebra** - Kenneth Hoffman và Ray Kunze, 1971, sách, Prentice-Hall. Chapter 5 defines the determinant as the unique alternating n-linear function with value 1 on the identity, as this book does.
- [Advanced Linear Algebra](https://doi.org/10.1007/978-0-387-72831-5) - Steven Roman, 2008, sách, Springer. Vector spaces over any field from the start; Chapter 1 treats subspaces, sums and direct sums.
- [Matrix Analysis](https://doi.org/10.1017/CBO9781139020411) - Roger A. Horn và Charles R. Johnson, 2013, sách, Cambridge University Press. Section 0.4 collects the facts on rank, among them the inequality of Sylvester for the rank of a product.
- [Über die charakteristischen Wurzeln einer linearen Substitution mit einer Anwendung auf die Theorie der Integralgleichungen](https://doi.org/10.1007/BF01450045) - Issai Schur, 1909, bài báo, Mathematische Annalen. In German. Proves that every complex square matrix is unitarily similar to a triangular one, and uses it to bound the sum of the squares of the eigenvalues.
- [On the invariant subspace problem for Banach spaces](https://doi.org/10.1007/BF02392260) - Per Enflo, 1987, bài báo, Acta Mathematica. Builds a bounded operator on a Banach space with no closed invariant subspace other than the zero subspace and the whole space. For the question on Hilbert space see claude2026isp.
- [A counterexample to the invariant subspace problem on l^2](https://github.com/anthropics/formal-math/tree/main/isp-hilbert-spaces) - Claude, 2026, bản thảo (miễn phí). Preprint of December 2026 (Hexagon 2612.00240) by the AI system Claude of Anthropic. Builds a contraction on the complex space l^2 whose only closed invariant subspaces are zero and the whole space. The repository holds the paper and a formal proof in Lean 4. Not refereed when this chapter was written.
- [A motivated explanation of the negative solution to the invariant subspace problem](https://arxiv.org/abs/2612.21477) - Terence Tao, 2026, bản thảo (miễn phí). Preprint of 14 December 2026, version 2 of 18 December. Explains the ideas behind the counterexample of claude2026isp. Not refereed when this chapter was written.

### Chương 5. Đa thức của toán tử

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/a2/polynomials-of-operators/).

Khái niệm chính: đa thức bất khả quy, đa thức của toán tử, đa thức tối tiểu, toán tử lũy linh, toán tử nửa đơn, phân tích Jordan-Chevalley.

- **Lectures on Quaternions** - William Rowan Hamilton, 1853, sách (miễn phí), Hodges and Smith. Shows that a linear function of a quaternion satisfies an equation of its own degree, a case of the Cayley-Hamilton theorem. Scans are in the public domain.
- [Linear Algebra Done Right](https://linear.axler.net/) - Sheldon Axler, 2024, sách (miễn phí), Springer. [doi](https://doi.org/10.1007/978-3-031-41026-0). Free PDF from the author's site under CC BY-NC.
- **Théorie des groupes de Lie, tome II: Groupes algébriques** - Claude Chevalley, 1951, sách, Hermann. Splits an operator into commuting semisimple and nilpotent parts, the decomposition that now carries the names of Jordan and Chevalley.
- **Linear Algebra** - Kenneth Hoffman và Ray Kunze, 1971, sách, Prentice-Hall. Chapter 5 defines the determinant as the unique alternating n-linear function with value 1 on the identity, as this book does.
- [Algebra](https://doi.org/10.1007/978-1-4613-0041-0) - Serge Lang, 2002, sách, Springer. Revised third edition. Chapter XIV treats one endomorphism through modules over a polynomial ring, with the Cayley-Hamilton theorem over a commutative ring. Chapter XVI treats the tensor product of modules by its universal property, with extension of the base ring.
- [Advanced Linear Algebra](https://doi.org/10.1007/978-0-387-72831-5) - Steven Roman, 2008, sách, Springer. Vector spaces over any field from the start; Chapter 1 treats subspaces, sums and direct sums.
- [Matrix Analysis](https://doi.org/10.1017/CBO9781139020411) - Roger A. Horn và Charles R. Johnson, 2013, sách, Cambridge University Press. Section 0.4 collects the facts on rank, among them the inequality of Sylvester for the rank of a product.
- [A memoir on the theory of matrices](https://doi.org/10.1098/rstl.1858.0002) - Arthur Cayley, 1858, bài báo (miễn phí), Philosophical Transactions of the Royal Society of London. Defines the sum and the product of matrices, the identity and the inverse, and notes that the product is not commutative. The Royal Society gives free access to the scan.
- [The probability that a matrix be nilpotent](https://doi.org/10.1215/ijm/1255454111) - N. J. Fine và I. N. Herstein, 1958, bài báo (miễn phí), Illinois Journal of Mathematics. Counts the nilpotent n by n matrices over a field with q elements, and finds q to the power n squared minus n.
- [Über lineare Substitutionen und bilineare Formen](https://doi.org/10.1515/crll.1878.84.1) - Ferdinand Georg Frobenius, 1878, bài báo, Journal für die reine und angewandte Mathematik. Proves the Cayley-Hamilton theorem for each size, and brings in the polynomial of least degree that kills a matrix. It also shows that the division algebras of finite dimension over the real numbers are the real numbers, the complex numbers and the quaternions.
- **Weierstrass and the theory of matrices** - Thomas Hawkins, 1977, bài báo, Archive for History of Exact Sciences. The history of the canonical forms from Weierstrass and Kronecker to Frobenius, with the minimal polynomial and the proof of the Cayley-Hamilton theorem.

### Chương 6. Dạng Jordan

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/a2/jordan-form/).

Khái niệm chính: vectơ riêng suy rộng, không gian riêng suy rộng, xích Jordan, khối Jordan, dạng Jordan, biểu đồ điểm, dạng Jordan thực.

- [Traité des substitutions et des équations algébriques](https://gallica.bnf.fr/ark:/12148/bpt6k26515m) - Camille Jordan, 1870, sách (miễn phí), Gauthier-Villars, Paris. In French. Book II, sections 157 to 160, reduces a linear substitution over a finite field to its canonical form, the first statement of the Jordan form.
- [Linear Algebra Done Right](https://linear.axler.net/) - Sheldon Axler, 2024, sách (miễn phí), Springer. [doi](https://doi.org/10.1007/978-3-031-41026-0). Free PDF from the author's site under CC BY-NC.
- **Linear Algebra** - Kenneth Hoffman và Ray Kunze, 1971, sách, Prentice-Hall. Chapter 5 defines the determinant as the unique alternating n-linear function with value 1 on the identity, as this book does.
- [Topics in Matrix Analysis](https://doi.org/10.1017/CBO9780511840371) - Roger A. Horn và Charles R. Johnson, 1991, sách, Cambridge University Press. Section 6.4 gives the conditions on the Jordan structure under which a singular matrix has a square root.
- [Advanced Linear Algebra](https://doi.org/10.1007/978-0-387-72831-5) - Steven Roman, 2008, sách, Springer. Vector spaces over any field from the start; Chapter 1 treats subspaces, sums and direct sums.
- [Matrix Analysis](https://doi.org/10.1017/CBO9781139020411) - Roger A. Horn và Charles R. Johnson, 2013, sách, Cambridge University Press. Section 0.4 collects the facts on rank, among them the inequality of Sylvester for the rank of a product.
- **Zur Theorie der bilinearen und quadratischen Formen** - Karl Weierstrass, 1868, bài báo (miễn phí), Monatsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin. In German. The elementary divisors of a pencil of bilinear forms, the invariants that decide equivalence over the complex numbers.
- **La controverse de 1874 entre Camille Jordan et Leopold Kronecker** - Frédéric Brechenmacher, 2007, bài báo (miễn phí), Revue d'histoire des mathématiques. In French. The dispute between Jordan and Kronecker on the canonical form and the invariants of Weierstrass.
- [Ill-conditioned eigensystems and the computation of the Jordan canonical form](https://doi.org/10.1137/1018113) - Gene H. Golub và James H. Wilkinson, 1976, bài báo, SIAM Review. Why the Jordan form cannot be computed in floating point, and what can be computed instead.

### Chương 7. Môđun trên F[x] và dạng chính tắc hữu tỉ

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/a2/rational-form/).

Khái niệm chính: môđun của toán tử, không gian con cyclic, ma trận đồng hành, dạng Smith, các nhân tử bất biến, dạng chính tắc hữu tỉ, các ước sơ cấp.

- **Linear Algebra** - Kenneth Hoffman và Ray Kunze, 1971, sách, Prentice-Hall. Chapter 5 defines the determinant as the unique alternating n-linear function with value 1 on the identity, as this book does.
- [Algebra](https://doi.org/10.1007/978-1-4613-0041-0) - Serge Lang, 2002, sách, Springer. Revised third edition. Chapter XIV treats one endomorphism through modules over a polynomial ring, with the Cayley-Hamilton theorem over a commutative ring. Chapter XVI treats the tensor product of modules by its universal property, with extension of the base ring.
- [Advanced Linear Algebra](https://doi.org/10.1007/978-0-387-72831-5) - Steven Roman, 2008, sách, Springer. Vector spaces over any field from the start; Chapter 1 treats subspaces, sums and direct sums.
- [Matrix Analysis](https://doi.org/10.1017/CBO9781139020411) - Roger A. Horn và Charles R. Johnson, 2013, sách, Cambridge University Press. Section 0.4 collects the facts on rank, among them the inequality of Sylvester for the rank of a product.
- [On systems of linear indeterminate equations and congruences](https://doi.org/10.1098/rstl.1861.0016) - Henry John Stephen Smith, 1861, bài báo (miễn phí), Philosophical Transactions of the Royal Society of London. The diagonal form of a matrix of integers under unimodular operations, with the gcds of the minors as its invariants.
- **Zur Theorie der bilinearen und quadratischen Formen** - Karl Weierstrass, 1868, bài báo (miễn phí), Monatsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin. In German. The elementary divisors of a pencil of bilinear forms, the invariants that decide equivalence over the complex numbers.
- [Theorie der linearen Formen mit ganzen Coefficienten](https://doi.org/10.1515/crll.1879.86.146) - Ferdinand Georg Frobenius, 1879, bài báo, Journal für die reine und angewandte Mathematik. In German. Reduces a matrix of integers or of polynomials to a diagonal form by elementary operations, and shows that two matrices are similar exactly when their characteristic matrices have the same invariant factors.
- [Abstrakter Aufbau der Idealtheorie in algebraischen Zahl- und Funktionenkörpern](https://doi.org/10.1007/BF01209152) - Emmy Noether, 1927, bài báo, Mathematische Annalen. Builds the theory of ideals from axioms on modules; the isomorphism theorems for modules are stated and used in their general form.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).

### Chương 8. Không gian tích trong phức

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/a2/complex-inner-products/).

Khái niệm chính: tích trong Hermite, chuyển vị liên hợp, biểu diễn Riesz, toán tử liên hợp, toán tử unita, tự liên hợp, biến đổi Fourier rời rạc.

- **Théorie analytique de la chaleur** - Joseph Fourier, 1822, sách (miễn phí), Firmin Didot. In French. Solves the heat equation with trigonometric series. Free scans on Gallica and the Internet Archive.
- [Linear Algebra Done Right](https://linear.axler.net/) - Sheldon Axler, 2024, sách (miễn phí), Springer. [doi](https://doi.org/10.1007/978-3-031-41026-0). Free PDF from the author's site under CC BY-NC.
- [Mathematische Grundlagen der Quantenmechanik](https://doi.org/10.1007/978-3-642-61409-5) - John von Neumann, 1932, sách, Springer. In German. Puts quantum mechanics on Hilbert space, with adjoint and self-adjoint operators. English translation by Robert T. Beyer, Princeton University Press, 1955.
- [Finite-Dimensional Vector Spaces](https://doi.org/10.1007/978-1-4612-6387-6) - Paul R. Halmos, 1958, sách, Van Nostrand. The book that made the abstract finite-dimensional vector space the standard course; Sections 5 to 8 treat independence, bases and dimension. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics.
- [Advanced Linear Algebra](https://doi.org/10.1007/978-0-387-72831-5) - Steven Roman, 2008, sách, Springer. Vector spaces over any field from the start; Chapter 1 treats subspaces, sums and direct sums.
- [Matrix Analysis](https://doi.org/10.1017/CBO9781139020411) - Roger A. Horn và Charles R. Johnson, 2013, sách, Cambridge University Press. Section 0.4 collects the facts on rank, among them the inequality of Sylvester for the rank of a product.
- **Remarque sur un théorème de M. Cauchy** - Charles Hermite, 1855, bài báo (miễn phí), Comptes rendus hebdomadaires des séances de l'Académie des sciences. In French. Shows that the forms now called Hermitian have real eigenvalues. Free on Gallica.
- **Sur les ensembles de fonctions et les opérations linéaires** - Maurice Fréchet, 1907, bài báo (miễn phí), Comptes rendus hebdomadaires des séances de l'Académie des sciences. In French. The same representation theorem as Riesz, found at the same time. Free on Gallica.
- **Sur une espèce de géométrie analytique des systèmes de fonctions sommables** - Frigyes Riesz, 1907, bài báo (miễn phí), Comptes rendus hebdomadaires des séances de l'Académie des sciences. In French. Represents each continuous linear functional on square integrable functions by an inner product. Free on Gallica.
- [An algorithm for the machine calculation of complex Fourier series](https://doi.org/10.1090/S0025-5718-1965-0178586-1) - James W. Cooley và John W. Tukey, 1965, bài báo (miễn phí), Mathematics of Computation. The fast Fourier transform, in five pages. Free from the AMS site.
- [Das algebraische Analogon zu einem Satze von Fejér](https://doi.org/10.1007/BF01212904) - Otto Toeplitz, 1918, bài báo, Mathematische Zeitschrift. In German. Introduces the numerical range of a matrix and proves that its boundary is convex.
- [Der Wertvorrat einer Bilinearform](https://doi.org/10.1007/BF01292610) - Felix Hausdorff, 1919, bài báo, Mathematische Zeitschrift. In German. It completes the work of Toeplitz and proves that the numerical range is convex.
- [A new notation for quantum mechanics](https://doi.org/10.1017/S0305004100021162) - Paul A. M. Dirac, 1939, bài báo, Mathematical Proceedings of the Cambridge Philosophical Society. Introduces the bra and ket notation, an inner product that is linear in its second slot.
- [Gauss and the history of the fast Fourier transform](https://doi.org/10.1109/MASSP.1984.1162257) - Michael T. Heideman, Don H. Johnson và cs., 1984, bài báo, IEEE ASSP Magazine. Finds the fast transform in an unpublished note of Gauss from about 1805, and follows it through the next 160 years.

### Chương 9. Toán tử chuẩn tắc và định lý phổ

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/a2/spectral/).

Khái niệm chính: dạng Schur, toán tử chuẩn tắc, toán tử dương, căn bậc hai của toán tử, phân tích cực.

- [Linear Algebra Done Right](https://linear.axler.net/) - Sheldon Axler, 2024, sách (miễn phí), Springer. [doi](https://doi.org/10.1007/978-3-031-41026-0). Free PDF from the author's site under CC BY-NC.
- [Mathematische Grundlagen der Quantenmechanik](https://doi.org/10.1007/978-3-642-61409-5) - John von Neumann, 1932, sách, Springer. In German. Puts quantum mechanics on Hilbert space, with adjoint and self-adjoint operators. English translation by Robert T. Beyer, Princeton University Press, 1955.
- [Finite-Dimensional Vector Spaces](https://doi.org/10.1007/978-1-4612-6387-6) - Paul R. Halmos, 1958, sách, Van Nostrand. The book that made the abstract finite-dimensional vector space the standard course; Sections 5 to 8 treat independence, bases and dimension. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics.
- [Accuracy and Stability of Numerical Algorithms](https://doi.org/10.1137/1.9780898718027) - Nicholas J. Higham, 2002, sách, SIAM. Chapter 9 analyses Gaussian elimination with partial pivoting; Chapter 28 collects test matrices, the Hilbert matrix among them.
- **Matrix Computations** - Gene H. Golub và Charles F. Van Loan, 2013, sách, Johns Hopkins University Press. Section 1.3 treats block matrices and Section 1.5 locality of memory; Chapter 3 treats LU factorization, and Section 4.3 banded systems.
- [Matrix Analysis](https://doi.org/10.1017/CBO9781139020411) - Roger A. Horn và Charles R. Johnson, 2013, sách, Cambridge University Press. Section 0.4 collects the facts on rank, among them the inequality of Sylvester for the rank of a product.
- [Sur les groupes linéaires, réels et orthogonaux](https://doi.org/10.24033/bsmf.665) - Léon Autonne, 1902, bài báo (miễn phí), Bulletin de la Société Mathématique de France. In French. Writes an invertible real matrix as the product of an orthogonal matrix and a positive symmetric matrix, the first form of the polar decomposition.
- [A Canonical Form for Real Matrices under Orthogonal Transformations](https://doi.org/10.1073/pnas.17.7.417) - Francis D. Murnaghan và Aurel Wintner, 1931, bài báo (miễn phí), Proceedings of the National Academy of Sciences of the United States of America. Proves the real form of the Schur theorem, with blocks of size 2 for the pairs of complex eigenvalues.
- [Über die charakteristischen Wurzeln einer linearen Substitution mit einer Anwendung auf die Theorie der Integralgleichungen](https://doi.org/10.1007/BF01450045) - Issai Schur, 1909, bài báo, Mathematische Annalen. In German. Proves that every complex square matrix is unitarily similar to a triangular one, and uses it to bound the sum of the squares of the eigenvalues.
- [Das algebraische Analogon zu einem Satze von Fejér](https://doi.org/10.1007/BF01212904) - Otto Toeplitz, 1918, bài báo, Mathematische Zeitschrift. In German. Introduces the numerical range of a matrix and proves that its boundary is convex.
- [Computing the Polar Decomposition, with Applications](https://doi.org/10.1137/0907079) - Nicholas J. Higham, 1986, bài báo, SIAM Journal on Scientific and Statistical Computing. Computes the unitary polar factor by the Newton iteration X = (X + X^{-*})/2 with a scaling that makes it fast, and studies its stability.

### Chương 10. Dạng song tuyến tính và dạng toàn phương

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/a2/forms/).

Khái niệm chính: dạng song tuyến tính, ma trận tương đẳng, dạng không suy biến, dạng toàn phương trên một trường, ký số, dạng thay phiên, cơ sở symplectic, dạng Hermite.

- [Linear Algebra Done Right](https://linear.axler.net/) - Sheldon Axler, 2024, sách (miễn phí), Springer. [doi](https://doi.org/10.1007/978-3-031-41026-0). Free PDF from the author's site under CC BY-NC.
- **Linear Algebra** - Kenneth Hoffman và Ray Kunze, 1971, sách, Prentice-Hall. Chapter 5 defines the determinant as the unique alternating n-linear function with value 1 on the identity, as this book does.
- [A Course in Arithmetic](https://doi.org/10.1007/978-1-4684-9884-4) - Jean-Pierre Serre, 1973, sách, Springer. Chapter IV classifies the quadratic forms over the finite fields, the p-adic fields and the rational numbers. Over a finite field of odd order the rank and the discriminant decide the class.
- [Algebra](https://doi.org/10.1007/978-1-4613-0041-0) - Serge Lang, 2002, sách, Springer. Revised third edition. Chapter XIV treats one endomorphism through modules over a polynomial ring, with the Cayley-Hamilton theorem over a commutative ring. Chapter XVI treats the tensor product of modules by its universal property, with extension of the base ring.
- [Advanced Linear Algebra](https://doi.org/10.1007/978-0-387-72831-5) - Steven Roman, 2008, sách, Springer. Vector spaces over any field from the start; Chapter 1 treats subspaces, sums and direct sums.
- **Remarque sur un théorème de M. Cauchy** - Charles Hermite, 1855, bài báo (miễn phí), Comptes rendus hebdomadaires des séances de l'Académie des sciences. In French. Shows that the forms now called Hermitian have real eigenvalues. Free on Gallica.
- [A demonstration of the theorem that every homogeneous quadratic polynomial is reducible by real orthogonal substitutions to the form of a sum of positive and negative squares](https://doi.org/10.1080/14786445208647087) - James Joseph Sylvester, 1852, bài báo, The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science, Series 4. The law of inertia of quadratic forms.
- [Ueber das Pfaffsche Problem](https://doi.org/10.1515/crll.1877.82.230) - Ferdinand Georg Frobenius, 1877, bài báo, Journal für die reine und angewandte Mathematik. In German. Studies the alternating bilinear forms and their normal form, and shows that the rank of an alternating form is even.
- [Theorie der quadratischen Formen in beliebigen Körpern](https://doi.org/10.1515/crll.1937.176.31) - Ernst Witt, 1937, bài báo, Journal für die reine und angewandte Mathematik. In German. Quadratic forms over any field of characteristic not 2. Proves the cancellation theorem and builds the ring of classes of forms now called the Witt ring.

### Chương 11. Tích tensor

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/a2/tensor-products/).

Khái niệm chính: ánh xạ song tuyến tính, tích tensor, tensor thuần, hạng tensor, tích Kronecker, phép co tensor, phức hóa, số mũ của phép nhân ma trận.

- [Accuracy and Stability of Numerical Algorithms](https://doi.org/10.1137/1.9780898718027) - Nicholas J. Higham, 2002, sách, SIAM. Chapter 9 analyses Gaussian elimination with partial pivoting; Chapter 28 collects test matrices, the Hilbert matrix among them.
- [Algebra](https://doi.org/10.1007/978-1-4613-0041-0) - Serge Lang, 2002, sách, Springer. Revised third edition. Chapter XIV treats one endomorphism through modules over a polynomial ring, with the Cayley-Hamilton theorem over a commutative ring. Chapter XVI treats the tensor product of modules by its universal property, with extension of the base ring.
- [Advanced Linear Algebra](https://doi.org/10.1007/978-0-387-72831-5) - Steven Roman, 2008, sách, Springer. Vector spaces over any field from the start; Chapter 1 treats subspaces, sums and direct sums.
- [Tensors: Geometry and Applications](https://doi.org/10.1090/gsm/128) - J. M. Landsberg, 2012, sách, American Mathematical Society. Rank and border rank of tensors, with a long chapter on the complexity of matrix multiplication.
- **Matrix Computations** - Gene H. Golub và Charles F. Van Loan, 2013, sách, Johns Hopkins University Press. Section 1.3 treats block matrices and Section 1.5 locality of memory; Chapter 3 treats LU factorization, and Section 4.3 banded systems.
- [Discovering faster matrix multiplication algorithms with reinforcement learning](https://doi.org/10.1038/s41586-022-05172-4) - Alhussein Fawzi, Matej Balog và cs., 2022, bài báo (miễn phí), Nature. A search program trained by reinforcement learning finds low-rank decompositions of matrix multiplication tensors, among them 47 products for 4 by 4 matrices modulo 2.
- [New bounds for matrix multiplication: from alpha to omega](https://arxiv.org/abs/2307.07970) - Virginia Vassilevska Williams, Yinzhan Xu và cs., 2024, bài báo (miễn phí), Proceedings of the 2024 Annual ACM-SIAM Symposium on Discrete Algorithms (SODA 2024). [doi](https://doi.org/10.1137/1.9781611977912.134). Proves the bound omega < 2.371552 for the exponent of matrix multiplication by a refined laser method.
- [More asymmetry yields faster matrix multiplication](https://arxiv.org/abs/2404.16349) - Josh Alman, Ran Duan và cs., 2025, bài báo (miễn phí), Proceedings of the 2025 Annual ACM-SIAM Symposium on Discrete Algorithms (SODA 2025). [doi](https://doi.org/10.1137/1.9781611978322.63). Proves the bound omega < 2.371339 for the exponent of matrix multiplication. The third arXiv version of August 2026 also quotes the bound 2.371177 of a later preprint.
- [The expression of a tensor or a polyadic as a sum of products](https://doi.org/10.1002/sapm192761164) - Frank L. Hitchcock, 1927, bài báo, Journal of Mathematics and Physics. Introduces the rank of a tensor with several indices as the least number of products in a sum that gives it.
- [Tensor products of Abelian groups](https://doi.org/10.1215/S0012-7094-38-00442-9) - Hassler Whitney, 1938, bài báo, Duke Mathematical Journal. Defines the tensor product of two abelian groups as a quotient of a free group, the construction that this chapter uses for vector spaces.
- [Gaussian elimination is not optimal](https://doi.org/10.1007/BF02165411) - Volker Strassen, 1969, bài báo, Numerische Mathematik. Multiplies two 2 by 2 matrices with seven multiplications, and so two n by n matrices with order n^(log2 7) operations.
- [On multiplication of 2 × 2 matrices](https://doi.org/10.1016/0024-3795(71)90009-7) - Shmuel Winograd, 1971, bài báo, Linear Algebra and its Applications. Proves that seven multiplications are necessary for the product of two 2 by 2 matrices, so the tensor of this product has rank exactly 7.
- [On the history of the Kronecker product](https://doi.org/10.1080/03081088308817548) - Harold V. Henderson, Friedrich Pukelsheim và cs., 1983, bài báo, Linear and Multilinear Algebra. Traces the Kronecker product and its determinant formula back to Zehfuss in 1858, and explains how the name of Kronecker came to it.
- [Tensor rank is NP-complete](https://doi.org/10.1016/0196-6774(90)90014-6) - Johan Håstad, 1990, bài báo, Journal of Algorithms. Proves that deciding whether a three-way table over a finite field has rank at most r is NP-complete, and that the problem over the rationals is NP-hard.
- [Improving the matrix multiplication exponent with modern optimization and AlphaEvolve](https://arxiv.org/abs/2608.16884) - Emilien Dupont, Marvin Eisenberger và cs., 2026, bản thảo (miễn phí). Preprint of 17 August 2026. Claims omega < 2.371177 with better parameters for the analysis of Alman and others (SODA 2025). Not refereed when this chapter was written.
- [An Upper Bound of 9/4 for the Matrix Multiplication Exponent](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/paper.pdf) - OpenAI, 2026, báo cáo (miễn phí), OpenAI. Claims that the exponent of matrix multiplication over the complex numbers is at most 9/4. Not refereed.
- [The matrix multiplication exponent is nine fourths](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) - OpenAI, 2026, báo cáo (miễn phí), OpenAI. Claims that the exponent of matrix multiplication is equal to 9/4 over each field. Not refereed.

### Chương 12. Đại số đa tuyến tính và đại số ngoài

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/a2/exterior-algebra/).

Khái niệm chính: ánh xạ đa tuyến tính, ánh xạ thay phiên, lũy thừa ngoài, tích ngoài, đại số ngoài, k-vectơ khả phân, tọa độ Plücker, toán tử sao Hodge và 1 khái niệm khác.

- **Die lineale Ausdehnungslehre, ein neuer Zweig der Mathematik** - Hermann Grassmann, 1844, sách (miễn phí), Otto Wigand, Leipzig. In German. The first theory of quantities of many dimensions built from sums and multiples. Lloyd C. Kannenberg translated it into English as A New Branch of Mathematics (Open Court, 1995).
- [Finite-Dimensional Vector Spaces](https://doi.org/10.1007/978-1-4612-6387-6) - Paul R. Halmos, 1958, sách, Van Nostrand. The book that made the abstract finite-dimensional vector space the standard course; Sections 5 to 8 treat independence, bases and dimension. Springer reprinted it in 1974 in the Undergraduate Texts in Mathematics.
- **Differential Forms with Applications to the Physical Sciences** - Harley Flanders, 1963, sách, Academic Press. Chapter 2 builds exterior algebra over a vector space, with the Hodge star, before the forms of calculus. Dover reprinted the book in 1989.
- **Calculus on Manifolds: A Modern Approach to Classical Theorems of Advanced Calculus** - Michael Spivak, 1965, sách, W. A. Benjamin. A short book on the calculus of several variables. Chapter 1 treats norms, inner products and the topology of R^n, and the last chapters prove the theorem of Stokes with differential forms.
- [Algebraic Geometry: A First Course](https://doi.org/10.1007/978-1-4757-2189-8) - Joe Harris, 1992, sách, Springer. Lecture 6 treats the Grassmannians and their embedding by Plücker coordinates.
- [Algebra](https://doi.org/10.1007/978-1-4613-0041-0) - Serge Lang, 2002, sách, Springer. Revised third edition. Chapter XIV treats one endomorphism through modules over a polynomial ring, with the Cayley-Hamilton theorem over a commutative ring. Chapter XVI treats the tensor product of modules by its universal property, with extension of the base ring.
- [Advanced Linear Algebra](https://doi.org/10.1007/978-0-387-72831-5) - Steven Roman, 2008, sách, Springer. Vector spaces over any field from the start; Chapter 1 treats subspaces, sums and direct sums.
- [On a new geometry of space](https://doi.org/10.1098/rstl.1865.0017) - Julius Plücker, 1865, bài báo (miễn phí), Philosophical Transactions of the Royal Society of London. Plücker describes a line in space by six coordinates that satisfy one quadratic equation, and builds a geometry whose elements are lines.

### Chương 13. Giải tích ma trận

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/a2/matrix-analysis/).

Khái niệm chính: bán kính phổ, đĩa Gershgorin, ma trận bất khả quy, ma trận nguyên thủy, nghiệm Perron.

- [Markov Chains and Mixing Times](https://pages.uoregon.edu/dlevin/MARKOV/) - David A. Levin, Yuval Peres và cs., 2017, sách (miễn phí), American Mathematical Society. The standard text on how fast a chain converges, with total variation distance and coupling as the main tools.
- [Accuracy and Stability of Numerical Algorithms](https://doi.org/10.1137/1.9780898718027) - Nicholas J. Higham, 2002, sách, SIAM. Chapter 9 analyses Gaussian elimination with partial pivoting; Chapter 28 collects test matrices, the Hilbert matrix among them.
- [Non-negative Matrices and Markov Chains](https://doi.org/10.1007/0-387-32792-4) - Eugene Seneta, 2006, sách, Springer. The revised printing of the second edition of 1981. Chapter 1 proves the theorems of Perron and Frobenius, and the later chapters apply them to Markov chains.
- [Matrix Analysis](https://doi.org/10.1017/CBO9781139020411) - Roger A. Horn và Charles R. Johnson, 2013, sách, Cambridge University Press. Section 0.4 collects the facts on rank, among them the inequality of Sylvester for the rank of a product.
- [Über die Abgrenzung der Eigenwerte einer Matrix](https://www.mathnet.ru/eng/im5235) - Semyon Gershgorin, 1931, bài báo (miễn phí), Izvestiya Akademii Nauk SSSR, Otdelenie Matematicheskikh i Estestvennykh Nauk. The disc theorem of the exercise exr:eig-gershgorin, in German. Math-Net.Ru gives the full text; "volume" here is the issue number 6 of the seventh series.
- [Über quadratische Formen mit reellen Koeffizienten](https://doi.org/10.1007/BF01693781) - Ernst Fischer, 1905, bài báo, Monatshefte für Mathematik und Physik. In German. The first statement of the min-max formula for the eigenvalues of a real quadratic form.
- [Zur Theorie der Matrices](https://doi.org/10.1007/BF01449896) - Oskar Perron, 1907, bài báo, Mathematische Annalen. The theorem that a matrix with positive entries has a positive eigenvalue of largest size with a positive eigenvector, the theorem of Perron of Section 9.1.
- **Über Matrizen aus nicht negativen Elementen** - Georg Frobenius, 1912, bài báo, Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin. In German. Extends the theorem of Perron to the irreducible nonnegative matrices, with the period and the eigenvalues on the circle of radius r.
- [Das asymptotische Verteilungsgesetz der Eigenwerte linearer partieller Differentialgleichungen (mit einer Anwendung auf die Theorie der Hohlraumstrahlung)](https://doi.org/10.1007/BF01456804) - Hermann Weyl, 1912, bài báo, Mathematische Annalen. In German. The law for the number of eigenvalues of the Laplacian below a bound, proved with the inequalities for the eigenvalues of a sum that now carry Weyl's name.
- [Über die Eigenwerte bei den Differentialgleichungen der mathematischen Physik](https://doi.org/10.1007/BF01199396) - Richard Courant, 1920, bài báo, Mathematische Zeitschrift. In German. The min-max principle for the eigenvalues of differential operators, used to compare the eigenvalues of different regions.
- [Einschließungssatz für die charakteristischen Zahlen von Matrizen](https://doi.org/10.1007/BF01180013) - Lothar Collatz, 1942, bài báo, Mathematische Zeitschrift. In German. The bounds min (Ax)_i / x_i and max (Ax)_i / x_i for the largest eigenvalue of a positive matrix.
- [Unzerlegbare, nicht negative Matrizen](https://doi.org/10.1007/BF02230720) - Helmut Wielandt, 1950, bài báo, Mathematische Zeitschrift. In German. The short proof of the theorem of Perron and Frobenius by the maximum of the Collatz-Wielandt function, which most books now follow.
- [The variation of the spectrum of a normal matrix](https://doi.org/10.1215/S0012-7094-53-02004-3) - Alan J. Hoffman và Helmut W. Wielandt, 1953, bài báo, Duke Mathematical Journal. The inequality that the eigenvalues of two normal matrices can be paired so that the sum of the squared distances is at most the squared Frobenius norm of the difference.
- [Norms and exclusion theorems](https://doi.org/10.1007/BF01386217) - Friedrich L. Bauer và C. T. Fike, 1960, bài báo, Numerische Mathematik. The bound kappa(V) times the norm of E for the eigenvalues of a perturbed diagonalizable matrix.
- [Condition estimates](https://doi.org/10.1137/0905023) - William W. Hager, 1984, bài báo, SIAM Journal on Scientific and Statistical Computing. The estimate of the 1-norm of the inverse from a few solves with A and its transpose, used by LAPACK in a refined form.
- [Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture](https://doi.org/10.4007/annals.2019.190.3.6) - Hao Huang, 2019, bài báo, Annals of Mathematics. A proof in six pages, by Cauchy interlacing for a signed adjacency matrix of the cube, of a conjecture that had been open for thirty years.

### Chương 14. Đại số tuyến tính số và con đường phía trước

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/a2/numerical-linear-algebra/).

Khái niệm chính: epsilon máy, ổn định ngược, ma trận Hessenberg, không gian con Krylov, phương pháp gradient liên hợp.

- **The Algebraic Eigenvalue Problem** - J. H. Wilkinson, 1965, sách, Clarendon Press. The error analysis of the methods for eigenvalues, with the shift that is now named after Wilkinson.
- [Numerical Linear Algebra](https://doi.org/10.1137/1.9780898719574) - Lloyd N. Trefethen và David Bau III, 1997, sách, SIAM. Lecture 20 counts the operations of Gaussian elimination; Lectures 21 and 22 treat pivoting and its stability.
- [Accuracy and Stability of Numerical Algorithms](https://doi.org/10.1137/1.9780898718027) - Nicholas J. Higham, 2002, sách, SIAM. Chapter 9 analyses Gaussian elimination with partial pivoting; Chapter 28 collects test matrices, the Hilbert matrix among them.
- **Matrix Computations** - Gene H. Golub và Charles F. Van Loan, 2013, sách, Johns Hopkins University Press. Section 1.3 treats block matrices and Section 1.5 locality of memory; Chapter 3 treats LU factorization, and Section 4.3 banded systems.
- [Rounding Errors in Algebraic Processes](https://doi.org/10.1137/1.9781611977523) - J. H. Wilkinson, 2023, sách, SIAM. The first book on backward error analysis, first published by Prentice-Hall in 1963 and reprinted by SIAM.
- [An iteration method for the solution of the eigenvalue problem of linear differential and integral operators](https://doi.org/10.6028/jres.045.026) - Cornelius Lanczos, 1950, bài báo (miễn phí), Journal of Research of the National Bureau of Standards. The three-term recurrence that makes a symmetric matrix tridiagonal on a Krylov subspace.
- [Methods of conjugate gradients for solving linear systems](https://doi.org/10.6028/jres.049.044) - Magnus R. Hestenes và Eduard Stiefel, 1952, bài báo (miễn phí), Journal of Research of the National Bureau of Standards. The method of conjugate gradients for a symmetric positive definite system.
- [Finding structure with randomness: probabilistic algorithms for constructing approximate matrix decompositions](https://arxiv.org/abs/0909.4061) - Nathan Halko, Per-Gunnar Martinsson và cs., 2011, bài báo (miễn phí), SIAM Review. [doi](https://doi.org/10.1137/090771806). A survey of randomized methods for low-rank approximation, with error bounds and the power steps of the randomized SVD.
- [The principle of minimized iterations in the solution of the matrix eigenvalue problem](https://doi.org/10.1090/qam/42792) - W. E. Arnoldi, 1951, bài báo, Quarterly of Applied Mathematics. The orthonormal basis of a Krylov subspace and the Hessenberg matrix that it gives for a general matrix.
- [The QR transformation: a unitary analogue to the LR transformation, Part 1](https://doi.org/10.1093/comjnl/4.3.265) - J. G. F. Francis, 1961, bài báo, The Computer Journal. The QR algorithm with shifts, run on a Hessenberg matrix.
- [Error analysis of direct methods of matrix inversion](https://doi.org/10.1145/321075.321076) - J. H. Wilkinson, 1961, bài báo, Journal of the ACM. The backward error analysis of Gaussian elimination, with the growth factor and the bound 2^(n-1) for partial pivoting.
- [The QR transformation, Part 2](https://doi.org/10.1093/comjnl/4.4.332) - J. G. F. Francis, 1962, bài báo, The Computer Journal. The implicit double shift, which finds pairs of complex eigenvalues of a real matrix in real arithmetic.
- [On some algorithms for the solution of the complete eigenvalue problem](https://doi.org/10.1016/0041-5553(63)90168-X) - Vera N. Kublanovskaya, 1962, bài báo, USSR Computational Mathematics and Mathematical Physics. The QR algorithm, found independently of Francis; the Russian original appeared in 1961.

## Khóa học

- [18.701 Algebra I](https://ocw.mit.edu/courses/18-701-algebra-i-fall-2010/) - MIT OpenCourseWare, Michael Artin, Fall 2010, bài tập (miễn phí). The course of Artin on groups, group actions, symmetry groups, the Jordan form, bilinear forms and the spectral theorem, with readings from his Algebra, eleven problem sets and handouts.
- [18.700 Linear Algebra](https://ocw.mit.edu/courses/18-700-linear-algebra-fall-2013/) - MIT OpenCourseWare, David Vogan, Fall 2013, bài giảng, bài tập (miễn phí). A proof based course that follows Axler from vector spaces to the spectral theorem and generalized eigenspaces, with nine problem sets and supplementary notes.
- [18.065 Matrix Methods in Data Analysis, Signal Processing, and Machine Learning](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/) - MIT OpenCourseWare, Gilbert Strang, Spring 2018, bài tập, video (miễn phí). Video lectures by Strang on the singular value decomposition, the closest matrix of rank k, least squares, gradient descent and neural nets, with problems for each lecture.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [Georg Frobenius](https://mathshistory.st-andrews.ac.uk/Biographies/Frobenius/) - 1849 đến 1917, Group theory and linear algebra. Created the character theory of finite groups, found the characters of the symmetric group, and related the prime ideals of a number field to the elements of its Galois group. Các tập: [A2](../volumes/A2-advanced-linear-algebra.md), [A3](../volumes/A3-groups.md), [A4](../volumes/A4-rings.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [A8](../volumes/A8-representations-of-finite-groups.md), [A15](../volumes/A15-finite-group-theory.md), [N4](../volumes/N4-ordinary-differential-equations.md) và 5 tập khác. Số công trình được trích dẫn: 16.
- [Helmut Wielandt](https://mathshistory.st-andrews.ac.uk/Biographies/Wielandt/) - 1910 đến 2001, Group theory and matrix theory. Proved the Sylow theorems by a group action, gave a new proof of the Perron-Frobenius theorem for irreducible matrices, and bounded with Hoffman the change of the spectrum of a normal matrix. Các tập: [A2](../volumes/A2-advanced-linear-algebra.md), [A3](../volumes/A3-groups.md), [A15](../volumes/A15-finite-group-theory.md), [A17](../volumes/A17-matrix-analysis.md), [N12](../volumes/N12-spectral-theory.md), [C3](../volumes/C3-numerical-linear-algebra.md). Số công trình được trích dẫn: 9.
- [Arthur Cayley](https://mathshistory.st-andrews.ac.uk/Biographies/Cayley/) - 1821 đến 1895, Algebra, matrices and invariant theory. Defined abstract groups by their multiplication tables, wrote the first memoir on the algebra of matrices with the Cayley-Hamilton theorem, and counted trees. Các tập: [F6](../volumes/F6-category-theory.md), [A1](../volumes/A1-linear-algebra.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A3](../volumes/A3-groups.md), [N2](../volumes/N2-multivariable-calculus.md), [N10](../volumes/N10-dynamical-systems.md), [G2](../volumes/G2-classical-geometry.md), [G17](../volumes/G17-geometric-group-theory.md) và 2 tập khác. Số công trình được trích dẫn: 8.
- [Charles Hermite](https://mathshistory.st-andrews.ac.uk/Biographies/Hermite/) - 1822 đến 1901, Number theory, algebra and analysis. Proved that e is transcendental, solved the quintic equation with elliptic modular functions, and studied the forms with conjugate symmetry that carry his name. Các tập: [A2](../volumes/A2-advanced-linear-algebra.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [G12](../volumes/G12-lie-groups.md), [T2](../volumes/T2-algebraic-number-theory.md), [T8](../volumes/T8-diophantine-approximation.md), [C7](../volumes/C7-combinatorial-optimization.md). Số công trình được trích dẫn: 6.
- [Emmy Noether](https://mathshistory.st-andrews.ac.uk/Biographies/Noether_Emmy/) - 1882 đến 1935, Abstract algebra and theoretical physics. Made ideals and chain conditions the language of rings in 1921, built representation theory on modules over algebras, and linked the symmetries of a variational problem to conservation laws. Các tập: [A2](../volumes/A2-advanced-linear-algebra.md), [A3](../volumes/A3-groups.md), [A4](../volumes/A4-rings.md), [A6](../volumes/A6-modules.md), [A7](../volumes/A7-commutative-algebra.md), [A8](../volumes/A8-representations-of-finite-groups.md), [A10](../volumes/A10-homological-algebra.md), [A18](../volumes/A18-noncommutative-rings.md) và 3 tập khác. Số công trình được trích dẫn: 9.
- [Ernst Steinitz](https://mathshistory.st-andrews.ac.uk/Biographies/Steinitz/) - 1871 đến 1928, Field theory. Wrote the 1910 memoir that founded the abstract theory of fields, with prime fields, transcendence bases and algebraic closures, and proved the exchange lemma for bases. Các tập: [A1](../volumes/A1-linear-algebra.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A4](../volumes/A4-rings.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [A7](../volumes/A7-commutative-algebra.md), [G26](../volumes/G26-convex-geometry.md). Số công trình được trích dẫn: 3.
- [Ernst Witt](https://mathshistory.st-andrews.ac.uk/Biographies/Witt/) - 1911 đến 1991, Algebra and quadratic forms. Proved that a finite division ring is commutative, built the theory of quadratic forms over any field, and defined the Witt vectors for fields of characteristic p. Các tập: [A2](../volumes/A2-advanced-linear-algebra.md), [A4](../volumes/A4-rings.md), [A6](../volumes/A6-modules.md), [A9](../volumes/A9-lie-algebras.md), [A15](../volumes/A15-finite-group-theory.md), [T5](../volumes/T5-local-fields.md), [D5](../volumes/D5-coding-theory.md), [D7](../volumes/D7-extremal-combinatorics.md). Số công trình được trích dẫn: 6.
- [Gregory H. Moore](https://russell.humanities.mcmaster.ca/our-work/collected-papers/) - History of logic and set theory. Wrote the history of Zermelo's axiom of choice that the set theory volume cites, and papers on the history of the axioms of linear algebra, of homeomorphism and of open and closed sets. Các tập: [F3](../volumes/F3-set-theory.md), [A1](../volumes/A1-linear-algebra.md), [A2](../volumes/A2-advanced-linear-algebra.md), [N3](../volumes/N3-real-analysis.md), [G1](../volumes/G1-topology.md). Số công trình được trích dẫn: 5.
- [Issai Schur](https://mathshistory.st-andrews.ac.uk/Biographies/Schur/) - 1875 đến 1941, Group representations and matrix theory. Founded the theory of projective representations, gave character theory a new base with Schur's lemma, and proved that a unitary change of basis makes a matrix triangular. Các tập: [A2](../volumes/A2-advanced-linear-algebra.md), [A3](../volumes/A3-groups.md), [A6](../volumes/A6-modules.md), [A8](../volumes/A8-representations-of-finite-groups.md), [A10](../volumes/A10-homological-algebra.md), [A15](../volumes/A15-finite-group-theory.md), [A17](../volumes/A17-matrix-analysis.md), [N7](../volumes/N7-functional-analysis.md) và 11 tập khác. Số công trình được trích dẫn: 14.
- [Jean-Pierre Serre](https://mathshistory.st-andrews.ac.uk/Biographies/Serre/) - Sinh năm 1926, Algebraic geometry, number theory and representation theory. Wrote the short texts on linear representations of finite groups, local fields, semisimple Lie algebras and trees that the volumes of shelves A and T cite. Các tập: [F6](../volumes/F6-category-theory.md), [F8](../volumes/F8-model-theory.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md), [A7](../volumes/A7-commutative-algebra.md), [A8](../volumes/A8-representations-of-finite-groups.md), [A9](../volumes/A9-lie-algebras.md) và 15 tập khác. Số công trình được trích dẫn: 17.
- [Serge Lang](https://mathshistory.st-andrews.ac.uk/Biographies/Lang/) - 1927 đến 2005, Algebra, number theory and Diophantine geometry. Wrote the graduate text Algebra that the volumes on rings, fields and modules cite, and worked on quasi-algebraic closure, transcendental numbers and Diophantine geometry. Các tập: [S9](../volumes/S9-ratio-and-rate.md), [S10](../volumes/S10-integers-and-rational-numbers.md), [S19](../volumes/S19-trigonometry.md), [F8](../volumes/F8-model-theory.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A4](../volumes/A4-rings.md), [A5](../volumes/A5-galois-theory.md), [A6](../volumes/A6-modules.md) và 3 tập khác. Số công trình được trích dẫn: 7.
- [Sheldon Axler](https://axler.net/) - Sinh năm 1949, Linear algebra and operator theory. Wrote Linear Algebra Done Right, which builds linear algebra on linear maps and puts determinants at the end, and gives the book as a free PDF. Các tập: [S18](../volumes/S18-exponentials-and-logarithms.md), [S19](../volumes/S19-trigonometry.md), [S24](../volumes/S24-precalculus.md), [F4](../volumes/F4-formal-mathematics.md), [A1](../volumes/A1-linear-algebra.md), [A2](../volumes/A2-advanced-linear-algebra.md), [N2](../volumes/N2-multivariable-calculus.md), [N5](../volumes/N5-complex-analysis.md) và 1 tập khác. Số công trình được trích dẫn: 4.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [A counterexample to the invariant subspace problem on l^2](https://github.com/anthropics/formal-math/tree/main/isp-hilbert-spaces) - Claude, 2026, bản thảo (miễn phí). Preprint of December 2026 (Hexagon 2612.00240) by the AI system Claude of Anthropic. Builds a contraction on the complex space l^2 whose only closed invariant subspaces are zero and the whole space. The repository holds the paper and a formal proof in Lean 4. Not refereed when this chapter was written.
- [Improving the matrix multiplication exponent with modern optimization and AlphaEvolve](https://arxiv.org/abs/2608.16884) - Emilien Dupont, Marvin Eisenberger và cs., 2026, bản thảo (miễn phí). Preprint of 17 August 2026. Claims omega < 2.371177 with better parameters for the analysis of Alman and others (SODA 2025). Not refereed when this chapter was written.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).
- [An Upper Bound of 9/4 for the Matrix Multiplication Exponent](https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/paper.pdf) - OpenAI, 2026, báo cáo (miễn phí), OpenAI. Claims that the exponent of matrix multiplication over the complex numbers is at most 9/4. Not refereed.
- [The matrix multiplication exponent is nine fourths](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf) - OpenAI, 2026, báo cáo (miễn phí), OpenAI. Claims that the exponent of matrix multiplication is equal to 9/4 over each field. Not refereed.
- [A motivated explanation of the negative solution to the invariant subspace problem](https://arxiv.org/abs/2612.21477) - Terence Tao, 2026, bản thảo (miễn phí). Preprint of 14 December 2026, version 2 of 18 December. Explains the ideas behind the counterexample of claude2026isp. Not refereed when this chapter was written.
- [More asymmetry yields faster matrix multiplication](https://arxiv.org/abs/2404.16349) - Josh Alman, Ran Duan và cs., 2025, bài báo (miễn phí), Proceedings of the 2025 Annual ACM-SIAM Symposium on Discrete Algorithms (SODA 2025). [doi](https://doi.org/10.1137/1.9781611978322.63). Proves the bound omega < 2.371339 for the exponent of matrix multiplication. The third arXiv version of August 2026 also quotes the bound 2.371177 of a later preprint.
- [New bounds for matrix multiplication: from alpha to omega](https://arxiv.org/abs/2307.07970) - Virginia Vassilevska Williams, Yinzhan Xu và cs., 2024, bài báo (miễn phí), Proceedings of the 2024 Annual ACM-SIAM Symposium on Discrete Algorithms (SODA 2024). [doi](https://doi.org/10.1137/1.9781611977912.134). Proves the bound omega < 2.371552 for the exponent of matrix multiplication by a refined laser method.
- [Discovering faster matrix multiplication algorithms with reinforcement learning](https://doi.org/10.1038/s41586-022-05172-4) - Alhussein Fawzi, Matej Balog và cs., 2022, bài báo (miễn phí), Nature. A search program trained by reinforcement learning finds low-rank decompositions of matrix multiplication tensors, among them 47 products for 4 by 4 matrices modulo 2.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/LinearAlgebra/Dual`, `Mathlib/LinearAlgebra/JordanChevalley.lean`, `Mathlib/LinearAlgebra/QuadraticForm`, `Mathlib/LinearAlgebra/TensorProduct`, `Mathlib/LinearAlgebra/ExteriorAlgebra`, `Mathlib/Algebra/Module/PID.lean`, `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
