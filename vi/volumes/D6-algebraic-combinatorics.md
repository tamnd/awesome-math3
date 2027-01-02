# D6 Tổ hợp đại số

Trang này bằng tiếng Anh: [English](../../volumes/D6-algebraic-combinatorics.md).

[Awesome Math 3.0](../README.md) / [Toán rời rạc](../shelves/D-discrete-mathematics.md) / D6

Sau đại học. Trạng thái: đang viết. Độ dài: 400 trang. Đã viết 4 trong số 12 chương.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/d6/) - Tập sách trên trang web, theo từng chương.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/D6-algebraic-combinatorics-vi.pdf) - Bản tiếng Việt của tập sách trong một tệp PDF, từ bản phát hành mới nhất.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/D6-algebraic-combinatorics-vi.epub) - Bản tiếng Việt của tập sách dưới dạng sách điện tử, từ bản phát hành mới nhất.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/D6-algebraic-combinatorics.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/D6-algebraic-combinatorics.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [D2 Tổ hợp](../volumes/D2-combinatorics.md), [A8 Biểu diễn của nhóm hữu hạn](../volumes/A8-representations-of-finite-groups.md).

## Vì sao nên đọc

Young tableaux, symmetric functions and the representations of the symmetric and general linear groups are one subject seen from three sides. This volume teaches the combinatorial side well enough that you can compute characters, tensor products and induced representations by moving boxes in tableaux.

**Cột mốc.** The Littlewood-Richardson rule, proved by jeu de taquin: the coefficient of s_nu in s_lambda s_mu counts Littlewood-Richardson tableaux, and it is the multiplicity in tensor products of representations of GL_n and in induced representations of symmetric groups.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Enumerative Combinatorics, Volume 2](https://doi.org/10.1017/CBO9780511609589) - Richard P. Stanley, 1999, sách, Cambridge University Press. With an appendix by Sergey Fomin. Chapter 7 treats symmetric functions, semistandard tableaux, the Jacobi-Trudi identity by paths that do not meet, and plane partitions with MacMahon's formula.
- [Symmetric Functions and Hall Polynomials](https://doi.org/10.1093/oso/9780198534891.001.0001) - I. G. Macdonald, 1995, sách, Oxford University Press. Chapter I is a systematic account of the ring of symmetric functions. Chapter II treats Hall polynomials, and Chapter III the Hall-Littlewood symmetric functions.
- [The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions](https://doi.org/10.1007/978-1-4757-6804-6) - Bruce E. Sagan, 2001, sách, Springer. Builds the Specht modules of the symmetric group from tableaux and polytabloids, proves the branching rule and the hook length formula, and treats the Robinson-Schensted-Knuth correspondence and symmetric functions with the Frobenius characteristic map.

## Các chương

### Chương 1. Phân hoạch, bảng Young và công thức độ dài móc

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/d6/partitions-tableaux/).

Khái niệm chính: dàn Young, biểu đồ lệch, dải ngang, dải dọc, bảng Young lệch, phép đối hợp Bender-Knuth, phân hoạch phẳng ngược, tương ứng Hillman-Grassl và 1 khái niệm khác.

- [Enumerative Combinatorics, Volume 2](https://doi.org/10.1017/CBO9780511609589) - Richard P. Stanley, 1999, sách, Cambridge University Press. With an appendix by Sergey Fomin. Chapter 7 treats symmetric functions, semistandard tableaux, the Jacobi-Trudi identity by paths that do not meet, and plane partitions with MacMahon's formula.
- [The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions](https://doi.org/10.1007/978-1-4757-6804-6) - Bruce E. Sagan, 2001, sách, Springer. Builds the Specht modules of the symmetric group from tableaux and polytabloids, proves the branching rule and the hook length formula, and treats the Robinson-Schensted-Knuth correspondence and symmetric functions with the Frobenius characteristic map.
- [Enumeration of plane partitions](https://doi.org/10.1016/0097-3165(72)90007-6) - Edward A. Bender và Donald E. Knuth, 1972, bài báo (miễn phí), Journal of Combinatorial Theory, Series A. Counts plane partitions by the number of their rows and columns and the size of their parts. The source of the involution that exchanges the numbers of entries i and i + 1 in a semistandard tableau.
- [Reverse plane partitions and tableau hook numbers](https://doi.org/10.1016/0097-3165(76)90065-0) - A. P. Hillman và R. M. Grassl, 1976, bài báo (miễn phí), Journal of Combinatorial Theory, Series A. A bijective proof of the product formula for the generating function of the reverse plane partitions of a shape, with one factor for each hook length.
- [Differential posets](https://doi.org/10.1090/S0894-0347-1988-0941434-9) - Richard P. Stanley, 1988, bài báo (miễn phí), Journal of the American Mathematical Society. Introduces the posets in which the operators that go up and down satisfy DU - UD = r. Young's lattice is the main example, with r = 1. The paper counts chains and walks in these posets.
- [Hook formulas for skew shapes I. q-analogues and bijections](https://doi.org/10.1016/j.jcta.2017.09.002) - Alejandro H. Morales, Igor Pak và cs., 2018, bài báo (miễn phí), Journal of Combinatorial Theory, Series A. Proves Naruse's formula for the number of standard tableaux of a skew shape in two ways, by factorial Schur functions and by the Hillman-Grassl correspondence, and gives two q-analogues.
- [On Quantitative Substitutional Analysis](https://doi.org/10.1112/plms/s1-33.1.97) - Alfred Young, 1900, bài báo, Proceedings of the London Mathematical Society. The first paper of the series on quantitative substitutional analysis. Introduces the arrays now called Young tableaux, and builds from their rows and columns elements of the group algebra of the symmetric group.
- [The hook graphs of the symmetric group](https://doi.org/10.4153/CJM-1954-030-1) - J. S. Frame, G. de B. Robinson và cs., 1954, bài báo, Canadian Journal of Mathematics. Proves the hook length formula, which gives the number of standard Young tableaux of a shape as n! divided by the product of the hook lengths of its cells.
- [Partition bijections, a survey](https://doi.org/10.1007/s11139-006-9576-1) - Igor Pak, 2006, bài báo, The Ramanujan Journal. Surveys the bijective proofs of partition identities, among them the maps of Glaisher, Sylvester and Franklin, the proofs of the Jacobi triple product, and the bijections for the Rogers-Ramanujan identities.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).

### Chương 2. Đa thức đối xứng và vành các hàm đối xứng

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/d6/ring-of-symmetric-functions/).

Khái niệm chính: vành các hàm đối xứng, hàm đối xứng đơn thức, hàm đối xứng sơ cấp, định lý cơ bản về hàm đối xứng, hàm đối xứng thuần nhất đầy đủ, phép đối hợp omega, hàm đối xứng tổng lũy thừa, phép đặc biệt hóa chính và 2 khái niệm khác.

- **Invention nouvelle en l'algèbre** - Albert Girard, 1629, sách, Guillaume Iansson Blaeuw. In French. A book on algebra that ends with a short treatise on the area of spherical triangles and polygons. It states that the area of a spherical triangle is to the hemisphere as the excess of its angle sum over two right angles is to four right angles. It also gives the sums of the first four powers of the roots of an equation in terms of its coefficients.
- **Arithmetica universalis; sive de compositione et resolutione arithmetica liber** - Isaac Newton, 1707, sách, Typis Academicis. In Latin. Newton's lectures on algebra, published by William Whiston. States without proof the rules, now Newton's identities, that give the sums of the powers of the roots of an equation from its coefficients.
- [Symmetric Functions and Hall Polynomials](https://doi.org/10.1093/oso/9780198534891.001.0001) - I. G. Macdonald, 1995, sách, Oxford University Press. Chapter I is a systematic account of the ring of symmetric functions. Chapter II treats Hall polynomials, and Chapter III the Hall-Littlewood symmetric functions.
- [Enumerative Combinatorics, Volume 2](https://doi.org/10.1017/CBO9780511609589) - Richard P. Stanley, 1999, sách, Cambridge University Press. With an appendix by Sergey Fomin. Chapter 7 treats symmetric functions, semistandard tableaux, the Jacobi-Trudi identity by paths that do not meet, and plane partitions with MacMahon's formula.
- [The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions](https://doi.org/10.1007/978-1-4757-6804-6) - Bruce E. Sagan, 2001, sách, Springer. Builds the Specht modules of the symmetric group from tableaux and polytabloids, proves the branching rule and the hook length formula, and treats the Robinson-Schensted-Knuth correspondence and symmetric functions with the Frobenius characteristic map.
- [De functionibus alternantibus earumque divisione per productum e differentiis elementorum conflatum](https://doi.org/10.1515/crll.1841.22.360) - Carl Gustav Jacob Jacobi, 1841, bài báo (miễn phí), Journal für die reine und angewandte Mathematik. In Latin. Alternating functions of n variables and their division by the product of the differences of the variables.
- [Invariant theory, tensors and group characters](https://doi.org/10.1098/rsta.1944.0001) - D. E. Littlewood, 1944, bài báo, Philosophical Transactions of the Royal Society of London. Series A, Mathematical and Physical Sciences. Uses the S-functions, now called Schur functions, to find the numbers of concomitants of ground forms.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).

### Chương 3. Các cơ sở cổ điển và tích trong Hall

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/d6/hall-inner-product/).

Khái niệm chính: bảng có tổng biên cho trước, nhân Cauchy, tích trong Hall, hàm đối xứng bị quên, toán tử làm lệch.

- [Symmetric Functions and Hall Polynomials](https://doi.org/10.1093/oso/9780198534891.001.0001) - I. G. Macdonald, 1995, sách, Oxford University Press. Chapter I is a systematic account of the ring of symmetric functions. Chapter II treats Hall polynomials, and Chapter III the Hall-Littlewood symmetric functions.
- [Enumerative Combinatorics, Volume 2](https://doi.org/10.1017/CBO9780511609589) - Richard P. Stanley, 1999, sách, Cambridge University Press. With an appendix by Sergey Fomin. Chapter 7 treats symmetric functions, semistandard tableaux, the Jacobi-Trudi identity by paths that do not meet, and plane partitions with MacMahon's formula.
- [Symmetric functions and P-recursiveness](https://doi.org/10.1016/0097-3165(90)90060-a) - Ira M. Gessel, 1990, bài báo (miễn phí), Journal of Combinatorial Theory, Series A. Counts regular graphs and other objects by the scalar product of symmetric functions, and reports that Redfield introduced this product in 1927 and Hall found it again in 1957.
- [The Theory of Group-Reduced Distributions](https://doi.org/10.2307/2370675) - J. Howard Redfield, 1927, bài báo, American Journal of Mathematics. Counts the classes of distributions under a group with the cycle index, ten years before Pólya. The paper went almost unnoticed until Harary and Palmer explained its methods in 1967.

### Chương 4. Hàm Schur: bảng Young và định thức luân phiên

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/d6/schur-functions/).

Khái niệm chính: hàm Schur, hàm Schur lệch, định thức luân phiên, công thức thương hai định thức luân phiên, định thức Cauchy, đẳng thức Cauchy, đẳng thức Cauchy đối ngẫu, quy tắc Pieri và 2 khái niệm khác.

- **Combinatory Analysis, Volume II** - Percy A. MacMahon, 1916, sách (miễn phí), Cambridge University Press. The second volume of MacMahon's treatise. It counts the plane partitions in a box and finds the product formula for their number.
- [Symmetric Functions and Hall Polynomials](https://doi.org/10.1093/oso/9780198534891.001.0001) - I. G. Macdonald, 1995, sách, Oxford University Press. Chapter I is a systematic account of the ring of symmetric functions. Chapter II treats Hall polynomials, and Chapter III the Hall-Littlewood symmetric functions.
- [Young Tableaux: With Applications to Representation Theory and Geometry](https://doi.org/10.1017/CBO9780511626241) - William Fulton, 1997, sách, Cambridge University Press. Part I builds the calculus of tableaux from row insertion and sliding, with the plactic monoid and the Littlewood-Richardson rule. Parts II and III apply it to representations of symmetric and general linear groups and to flag varieties.
- [Proofs and Confirmations: The Story of the Alternating-Sign Matrix Conjecture](https://doi.org/10.1017/CBO9780511613449) - David M. Bressoud, 1999, sách, Cambridge University Press. The story of the alternating-sign matrix conjecture and of its proof.
- [Enumerative Combinatorics, Volume 2](https://doi.org/10.1017/CBO9780511609589) - Richard P. Stanley, 1999, sách, Cambridge University Press. With an appendix by Sergey Fomin. Chapter 7 treats symmetric functions, semistandard tableaux, the Jacobi-Trudi identity by paths that do not meet, and plane partitions with MacMahon's formula.
- [De functionibus alternantibus earumque divisione per productum e differentiis elementorum conflatum](https://doi.org/10.1515/crll.1841.22.360) - Carl Gustav Jacob Jacobi, 1841, bài báo (miễn phí), Journal für die reine und angewandte Mathematik. In Latin. Alternating functions of n variables and their division by the product of the differences of the variables.
- [Ueber den Zusammenhang zwischen einigen Formen von symmetrischen Functionen](https://doi.org/10.1515/crll.1882.93.89) - C. Kostka, 1882, bài báo, Journal für die reine und angewandte Mathematik. In German. The title is "On the connection between some forms of symmetric functions".

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Young Tableaux: With Applications to Representation Theory and Geometry](https://doi.org/10.1017/CBO9780511626241) - William Fulton, 1996, sách, Cambridge University Press. A short text on tableaux, from the Schensted and jeu de taquin operations to the Littlewood-Richardson rule, with the representations of symmetric and general linear groups and the geometry of flag varieties.
- [On vanishing of Kronecker coefficients](https://doi.org/10.1007/s00037-017-0158-y) - Christian Ikenmeyer, Ketan D. Mulmuley và cs., 2017, bài báo, Computational Complexity. Shows that deciding whether a Kronecker coefficient of the symmetric group is positive is NP-hard, and links this to geometric complexity theory.
- [A proof of the shuffle conjecture](https://doi.org/10.1090/jams/893) - Erik Carlsson và Anton Mellit, 2018, bài báo, Journal of the American Mathematical Society. Proves the shuffle conjecture, which gives the Frobenius series of the diagonal harmonics as a sum over parking functions, with a new algebra of operators, the Dyck path algebra.
- [No occurrence obstructions in geometric complexity theory](https://doi.org/10.1090/jams/908) - Peter Bürgisser, Christian Ikenmeyer và cs., 2019, bài báo, Journal of the American Mathematical Society. Shows that occurrence obstructions cannot separate the permanent from the determinant, which closes one approach of geometric complexity theory.
- [A proof of the Stanley-Stembridge conjecture](https://arxiv.org/abs/2410.12758) - Tatsuyuki Hikita, 2024, bản thảo (miễn phí). Proves that the chromatic symmetric function of the incomparability graph of a unit interval order is e-positive, the conjecture of Stanley and Stembridge.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Christian Ikenmeyer** - Các tập: [D6](../volumes/D6-algebraic-combinatorics.md). Số công trình được trích dẫn: 2.
- **Greta Panova** - Các tập: [D6](../volumes/D6-algebraic-combinatorics.md), [D13](../volumes/D13-posets-lattices-matroids.md). Số công trình được trích dẫn: 3.
- **Igor Pak** - Các tập: [G26](../volumes/G26-convex-geometry.md), [D2](../volumes/D2-combinatorics.md), [D6](../volumes/D6-algebraic-combinatorics.md), [D13](../volumes/D13-posets-lattices-matroids.md), [D20](../volumes/D20-linear-extensions-and-dimension.md). Số công trình được trích dẫn: 4.
- [Richard P. Stanley](https://math.mit.edu/~rstan/) - Sinh năm 1944, Enumerative and algebraic combinatorics. Wrote Enumerative Combinatorics and Catalan Numbers, the main sources of D2, and proved that the chromatic polynomial at -1 counts the acyclic orientations of a graph, a theorem of D3. Các tập: [A2](../volumes/A2-advanced-linear-algebra.md), [A9](../volumes/A9-lie-algebras.md), [G26](../volumes/G26-convex-geometry.md), [D1](../volumes/D1-discrete-mathematics.md), [D2](../volumes/D2-combinatorics.md), [D3](../volumes/D3-graph-theory.md), [D6](../volumes/D6-algebraic-combinatorics.md), [D11](../volumes/D11-olympiad-combinatorics.md) và 2 tập khác. Số công trình được trích dẫn: 11.
- [William Fulton](https://lsa.umich.edu/content/dam/math-assets/math-document/W--Fulton-memoir.pdf) - Sinh năm 1939, Algebraic geometry. Fulton wrote Algebraic Curves, a first course in algebraic geometry, and Algebraic Topology: A First Course, which the reader meets in G5, G6 and G7. Các tập: [A8](../volumes/A8-representations-of-finite-groups.md), [A9](../volumes/A9-lie-algebras.md), [N2](../volumes/N2-multivariable-calculus.md), [G5](../volumes/G5-algebraic-topology.md), [G6](../volumes/G6-riemann-surfaces.md), [G7](../volumes/G7-algebraic-varieties.md), [G14](../volumes/G14-cohomology-of-schemes.md), [G38](../volumes/G38-enumerative-geometry.md) và 1 tập khác. Số công trình được trích dẫn: 7.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).
- [A proof of the Stanley-Stembridge conjecture](https://arxiv.org/abs/2410.12758) - Tatsuyuki Hikita, 2024, bản thảo (miễn phí). Proves that the chromatic symmetric function of the incomparability graph of a unit interval order is e-positive, the conjecture of Stanley and Stembridge.

## Nghiên cứu gần đây trong kế hoạch

The shuffle conjecture on diagonal harmonics was proved by Carlsson and Mellit (2018). A proof of the Stanley-Stembridge conjecture on the e-positivity of chromatic symmetric functions of unit interval graphs was posted by Hikita in 2024. Deciding the positivity of Kronecker coefficients is NP-hard (Ikenmeyer, Mulmuley and Walter, 2017), and occurrence obstructions cannot separate the permanent from the determinant in geometric complexity theory (Bürgisser, Ikenmeyer and Panova, 2019). A combinatorial rule for the Kronecker coefficients and for plethysm coefficients is still open, and the question of which such coefficients are counted by a #P function drives a line of work by Pak and coauthors.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Combinatorics/Young` (`YoungDiagram.lean`, `SemistandardTableau.lean`), `Mathlib/RingTheory/MvPolynomial/Symmetric` (including `FundamentalTheorem.lean`, `NewtonIdentities.lean`), `Mathlib/RepresentationTheory`; Schur functions and RSK have little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
