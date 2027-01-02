# G11 Các lớp đặc trưng

Trang này bằng tiếng Anh: [English](../../volumes/G11-characteristic-classes.md).

[Awesome Math 3.0](../README.md) / [Hình học và tôpô](../shelves/G-geometry-and-topology.md) / G11

Sau đại học. Trạng thái: đang viết. Độ dài: 400 trang. Đã viết 2 trong số 11 chương.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/g11/) - Tập sách trên trang web, theo từng chương.
- [PDF](https://github.com/tamnd/math3-handbook/releases/latest/download/G11-characteristic-classes-vi.pdf) - Bản tiếng Việt của tập sách trong một tệp PDF, từ bản phát hành mới nhất.
- [EPUB](https://github.com/tamnd/math3-handbook/releases/latest/download/G11-characteristic-classes-vi.epub) - Bản tiếng Việt của tập sách dưới dạng sách điện tử, từ bản phát hành mới nhất.
- [PDF tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/G11-characteristic-classes.pdf) - Bản tiếng Anh trong một tệp PDF.
- [EPUB tiếng Anh](https://github.com/tamnd/math3-handbook/releases/latest/download/G11-characteristic-classes.epub) - Bản tiếng Anh dưới dạng sách điện tử.

## Trước và sau

Đọc trước: [G8 Hình học Riemann](../volumes/G8-riemannian-geometry.md), [G9 Tôpô vi phân](../volumes/G9-differential-topology.md).

Đọc tiếp: [N28 Index Theory](../volumes/N28-index-theory.md), [G15 Complex Geometry](../volumes/G15-complex-geometry.md), [G21 Gauge Theory](../volumes/G21-gauge-theory.md), [G28 Surgery Theory](../volumes/G28-surgery-theory.md), [G34 Homotopy Groups of Spheres](../volumes/G34-homotopy-groups-of-spheres.md), [C16 Quantum Field Theory](../volumes/C16-quantum-field-theory.md), [X10 Chromatic Homotopy Theory](../volumes/X10-chromatic-homotopy-theory.md).

## Vì sao nên đọc

Can you comb the hair on a sphere, or embed the real projective plane in R^3? Characteristic classes answer such questions: they are cohomology classes that measure how a vector bundle twists. This volume builds them in topology and in differential geometry, and you will use them to prove the signature theorem.

**Cột mốc.** The Hirzebruch signature theorem: the signature of a closed oriented 4k-manifold is its L-genus, a polynomial in its Pontryagin classes.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, sách (miễn phí), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- **Characteristic Classes** - John W. Milnor và James D. Stasheff, 1974, sách, Princeton University Press. Lectures of 1957 by Milnor, written up with Stasheff. The first sections define vector bundles with the tangent, normal and canonical line bundles as examples, and build induced bundles, Whitney sums and tensor products, before the Stiefel-Whitney, Chern and Pontrjagin classes.
- [K-Theory](https://doi.org/10.1201/9780429493546) - Michael F. Atiyah, 2018, sách, CRC Press. Atiyah's 1967 lectures, with notes by D. W. Anderson, on vector bundles, the K-theory functor and operations in K-theory, in the CRC Press reissue.

## Các chương

### Chương 1. Phân thớ vectơ và không gian phân loại

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/g11/classifying-spaces/).

Khái niệm chính: ký hiệu Schubert, ánh xạ phân loại của phân thớ, phân thớ vectơ phổ dụng, không gian phân loại.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, sách (miễn phí), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- [Construction of Universal Bundles, I](https://doi.org/10.2307/1969609) - John Milnor, 1956, bài báo, Annals of Mathematics. The first part of a paper on universal bundles. Hatcher cites the two parts together for a fibre bundle G -> EG -> BG with EG contractible, for each topological group G.
- [Construction of Universal Bundles, II](https://doi.org/10.2307/1970012) - John Milnor, 1956, bài báo, Annals of Mathematics. The second part of a paper on universal bundles. Hatcher cites the two parts together for a fibre bundle G -> EG -> BG with EG contractible, for each topological group G.
- [Vector Bundles and K-Theory](https://pi.math.cornell.edu/~hatcher/VBKT/VB.pdf) - Allen Hatcher, 2017, bài giảng (miễn phí). Version 2.2, November 2017. The appendix on paracompactness proves in Proposition 1.20 that each CW complex is paracompact; there a paracompact space is Hausdorff by definition.
- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).

### Chương 2. Các lớp Stiefel-Whitney

[Đọc chương này trực tuyến](https://math3.tamnd.com/vi/read/g11/stiefel-whitney/).

Khái niệm chính: định lý Leray-Hirsch, lớp đặc trưng, lớp Stiefel-Whitney, nguyên lý chẻ, số Stiefel-Whitney.

- [Algebraic Topology](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) - Allen Hatcher, 2002, sách (miễn phí), Cambridge University Press. A standard text on homotopy, homology and cohomology. Its Theorem 2.27 proves that simplicial and singular homology agree for a Delta-complex.
- **Characteristic Classes** - John W. Milnor và James D. Stasheff, 1974, sách, Princeton University Press. Lectures of 1957 by Milnor, written up with Stasheff. The first sections define vector bundles with the tangent, normal and canonical line bundles as examples, and build induced bundles, Whitney sums and tensor products, before the Stiefel-Whitney, Chern and Pontrjagin classes.
- [Quelques propriétés globales des variétés différentiables](https://doi.org/10.1007/BF02566923) - René Thom, 1954, bài báo (miễn phí), Commentarii Mathematici Helvetici. Introduces maps in general position to a submanifold, the spaces now named after Thom, and the cobordism groups of manifolds.
- [Spin structures on manifolds](https://doi.org/10.5169/seals-38784) - John Milnor, 1963, bài báo (miễn phí), L'Enseignement Mathématique. Page 199 says that an SO(n)-bundle can be given a spin structure exactly if its class w_2 is zero.
- [Richtungsfelder und Fernparallelismus in n-dimensionalen Mannigfaltigkeiten](https://doi.org/10.1007/BF01199559) - Eduard Stiefel, 1935, bài báo, Commentarii Mathematici Helvetici. In German. Studies systems of m direction fields on a closed manifold by homology classes that measure the obstruction, and shows that a closed orientable manifold of dimension 3 is parallelizable.
- [Erzeugende der Thomschen Algebra N](https://doi.org/10.1007/BF01473868) - Albrecht Dold, 1956, bài báo, Mathematische Zeitschrift. Gives closed manifolds whose classes generate the ring of cobordism without orientation, also in the odd dimensions of the list of Thom.
- [On the non-existence of elements of Hopf invariant one](https://doi.org/10.2307/1970147) - John Frank Adams, 1960, bài báo, Annals of Mathematics. Proves with secondary operations in cohomology that a map S^(2n-1) -> S^n of Hopf invariant one exists only for n = 2, 4 and 8. So R^n carries the product of a division algebra and S^(n-1) is parallelizable only for n = 1, 2, 4 and 8.
- [Vector Bundles and K-Theory](https://pi.math.cornell.edu/~hatcher/VBKT/VB.pdf) - Allen Hatcher, 2017, bài giảng (miễn phí). Version 2.2, November 2017. The appendix on paracompactness proves in Proposition 1.20 that each CW complex is paracompact; there a paracompact space is Hausdorff by definition.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [K-Theory](https://doi.org/10.1201/9780429493546) - Michael F. Atiyah, 2018, sách, CRC Press. Atiyah's 1967 lectures, with notes by D. W. Anderson, on vector bundles, the K-theory functor and operations in K-theory, in the CRC Press reissue.
- [Reflection positivity and invertible topological phases](https://arxiv.org/abs/1604.06527) - Daniel S. Freed và Michael J. Hopkins, 2021, bài báo (miễn phí), Geometry & Topology. [doi](https://doi.org/10.2140/gt.2021.25.1165). Gives a formula for the group of symmetry protected topological phases in terms of Thom's bordism spectra, by reflection positivity and stable homotopy theory, with computations for fermionic systems.
- [Intersection forms of spin 4-manifolds and the Pin(2)-equivariant Mahowald invariant](https://arxiv.org/abs/1812.04052) - Michael J. Hopkins, Jianfeng Lin và cs., 2022, bài báo (miễn phí), Communications of the American Mathematical Society. [doi](https://doi.org/10.1090/cams/4). Proves a 10/8+4 theorem for the intersection forms of closed spin 4-manifolds by Pin(2)-equivariant Mahowald invariants, cell diagrams and the Atiyah-Hirzebruch spectral sequence.

## Khóa học

- [18.906 Algebraic Topology II](https://ocw.mit.edu/courses/18-906-algebraic-topology-ii-spring-2020/) - MIT OpenCourseWare, Haynes Miller, Spring 2020, bài giảng, bài tập (miễn phí). The second term of graduate algebraic topology, with lecture notes and problem sets on homotopy theory, obstruction theory, classifying spaces, spectral sequences, characteristic classes and Steenrod operations.
- [M392C Bordism: Old and New](https://people.math.harvard.edu/~dafr/M392C-2012/index.html) - University of Texas at Austin, Dan Freed, bài giảng, bài tập (miễn phí). Notes of 24 lectures and four homework sets, from the Pontrjagin-Thom theorem and characteristic classes to bordism categories, invertible field theories and the cobordism hypothesis.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [John Milnor](https://www.math.stonybrook.edu/~jack/) - Sinh năm 1931, Differential topology. Milnor found exotic 7-spheres, counted homotopy spheres with Kervaire, and wrote Morse Theory, Topology from the Differentiable Viewpoint, the h-cobordism lectures and Characteristic Classes with Stasheff, texts that the reader meets in G4, G8 and G9. Các tập: [F14](../volumes/F14-monoidal-categories.md), [A10](../volumes/A10-homological-algebra.md), [A13](../volumes/A13-algebraic-k-theory.md), [N10](../volumes/N10-dynamical-systems.md), [G3](../volumes/G3-curves-and-surfaces.md), [G4](../volumes/G4-manifolds.md), [G5](../volumes/G5-algebraic-topology.md), [G8](../volumes/G8-riemannian-geometry.md) và 4 tập khác. Số công trình được trích dẫn: 24.
- **Allen Hatcher** - Các tập: [F11](../volumes/F11-homotopy-type-theory.md), [G4](../volumes/G4-manifolds.md), [G5](../volumes/G5-algebraic-topology.md), [G6](../volumes/G6-riemann-surfaces.md), [G9](../volumes/G9-differential-topology.md), [G10](../volumes/G10-homotopy-theory.md), [G11](../volumes/G11-characteristic-classes.md), [G27](../volumes/G27-dimension-and-continua.md) và 1 tập khác. Số công trình được trích dẫn: 3.
- **Michael J. Hopkins** - Các tập: [G9](../volumes/G9-differential-topology.md), [G11](../volumes/G11-characteristic-classes.md), [G35](../volumes/G35-equivariant-homotopy-theory.md), [X7](../volumes/X7-topological-field-theory.md). Số công trình được trích dẫn: 4.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Mathlib, the mathematical library of Lean 4](https://github.com/leanprover-community/mathlib4) - The mathlib Community, 2026, phần mềm (miễn phí). Used for the lemmas add_left_inj and mul_left_inj' (cancel a term or a nonzero factor on both sides of an equation), the order lemmas in Mathlib/Algebra/Order/Field/Basic.lean, and the tactics ring (Mathlib/Tactic/Ring) and linarith (Mathlib/Tactic/Linarith). Also LieAlgebra.loopAlgebra and LieAlgebra.LoopAlgebra.twoCocycleOfBilinear (Mathlib/Algebra/Lie/Loop.lean) and LieAlgebra.Extension.ofTwoCocycle (Mathlib/Algebra/Lie/Extension.lean). Also the files Defs.lean, FundamentalTheorem.lean and NewtonIdentities.lean in Mathlib/RingTheory/MvPolynomial/Symmetric. Also SkewPolynomial with the lemmas C_mul_X_eq_monomial, monomial_zero_left and X_mul_monomial (Mathlib/Algebra/SkewPolynomial/Basic.lean). Also FreeAlgebra.lift (Mathlib/Algebra/FreeAlgebra.lean), Algebra.TensorProduct.tmul_mul_tmul (Mathlib/RingTheory/TensorProduct/Basic.lean), Matrix.aeval_self_charpoly (Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean) and ExteriorAlgebra (Mathlib/LinearAlgebra/ExteriorAlgebra/Basic.lean).
- [Intersection forms of spin 4-manifolds and the Pin(2)-equivariant Mahowald invariant](https://arxiv.org/abs/1812.04052) - Michael J. Hopkins, Jianfeng Lin và cs., 2022, bài báo (miễn phí), Communications of the American Mathematical Society. [doi](https://doi.org/10.1090/cams/4). Proves a 10/8+4 theorem for the intersection forms of closed spin 4-manifolds by Pin(2)-equivariant Mahowald invariants, cell diagrams and the Atiyah-Hirzebruch spectral sequence.
- [Reflection positivity and invertible topological phases](https://arxiv.org/abs/1604.06527) - Daniel S. Freed và Michael J. Hopkins, 2021, bài báo (miễn phí), Geometry & Topology. [doi](https://doi.org/10.2140/gt.2021.25.1165). Gives a formula for the group of symmetry protected topological phases in terms of Thom's bordism spectra, by reflection positivity and stable homotopy theory, with computations for fermionic systems.

## Nghiên cứu gần đây trong kế hoạch

An improvement of Furuta's 10/8 inequality for spin 4-manifolds, by equivariant stable homotopy theory (Hopkins, Lin, Shi and Xu). The classification of invertible topological phases of matter by bordism groups (Freed and Hopkins, 2021). Fibre bundles and vector bundles are in Mathlib; characteristic classes are not yet.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Topology/FiberBundle`, `Mathlib/Topology/VectorBundle`, `Mathlib/Geometry/Manifold/VectorBundle`. Little support beyond the bundles themselves.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
