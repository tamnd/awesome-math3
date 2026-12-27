# F25 Tensor Categories

Trang này bằng tiếng Anh: [English](../../volumes/F25-tensor-categories.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F25

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [F14 Phạm trù monoidal](../volumes/F14-monoidal-categories.md), [A9 Đại số Lie](../volumes/A9-lie-algebras.md).

Đọc tiếp: [X7 Topological Field Theory](../volumes/X7-topological-field-theory.md).

## Vì sao nên đọc

Fusion and modular tensor categories are the algebra behind quantum invariants of knots and 3-manifolds, behind subfactors, and behind the anyons of topological quantum computing. This volume takes you to the classification problems that drive the field.

**Cột mốc.** The rank-finiteness theorem of Bruillard, Ng, Rowell and Wang (2016): for each $n$ there are finitely many modular tensor categories of rank $n$, up to equivalence.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Quantum Invariants of Knots and 3-Manifolds](https://doi.org/10.1515/9783110435221) - Vladimir G. Turaev, 2016, sách, De Gruyter. Builds invariants of knots and 3-manifolds and topological quantum field theories from modular categories, after the work of Reshetikhin and Turaev.
- [Lectures on Tensor Categories and Modular Functors](https://doi.org/10.1090/ulect/021) - Bojko Bakalov và Alexander Kirillov, 2001, sách, American Mathematical Society. Lectures on braided, ribbon and modular tensor categories and their link to 3-dimensional topological field theory, 2-dimensional modular functors and conformal field theory.

## Các chương trong kế hoạch

1 Fusion categories and their Grothendieck rings; 2 Frobenius-Perron dimensions; 3 Module categories and Morita equivalence; 4 The Drinfeld centre; 5 Braided fusion categories and modular tensor categories; 6 Modular data and the congruence subgroup theorem; 7 Quantum groups at roots of unity and their fusion categories; 8 Subfactors and exotic fusion categories; 9 Rank-finiteness and the classification of modular categories of small rank; 10 Symmetric tensor categories in positive characteristic; 11 Fusion 2-categories; 12 Open problems: the property F conjecture and the reach of quantum groups.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Lectures on Tensor Categories and Modular Functors](https://doi.org/10.1090/ulect/021) - Bojko Bakalov và Alexander Kirillov, 2001, sách, American Mathematical Society. Lectures on braided, ribbon and modular tensor categories and their link to 3-dimensional topological field theory, 2-dimensional modular functors and conformal field theory.
- [Quantum Invariants of Knots and 3-Manifolds](https://doi.org/10.1515/9783110435221) - Vladimir G. Turaev, 2016, sách, De Gruyter. Builds invariants of knots and 3-manifolds and topological quantum field theories from modular categories, after the work of Reshetikhin and Turaev.
- [Congruence Subgroups and Generalized Frobenius-Schur Indicators](https://doi.org/10.1007/s00220-010-1096-6) - Siu-Hung Ng và Peter Schauenburg, 2010, bài báo (miễn phí), Communications in Mathematical Physics. Defines generalized Frobenius-Schur indicators for a class of tensor categories and uses them to prove that the kernel of the modular representation of a modular category is a congruence subgroup.

## Nguồn trong kế hoạch

Etingof, Gelaki, Nikshych and Ostrik, Tensor Categories (2015); Bakalov and Kirillov, Lectures on Tensor Categories and Modular Functors (2001); Turaev, Quantum Invariants of Knots and 3-Manifolds (2016).

### Nghiên cứu gần đây trong kế hoạch

The congruence property of modular data (Ng and Schauenburg, 2010); rank-finiteness (Bruillard, Ng, Rowell and Wang, 2016) and the classification of modular categories of small rank; the extended Haagerup subfactor and its fusion categories (Bigelow, Morrison, Peters and Snyder, 2012), which no quantum group is known to give; Frobenius exact symmetric tensor categories in positive characteristic (Coulembier, Etingof and Ostrik); fusion 2-categories (Douglas and Reutter); the classification of topological orders in terms of higher fusion categories (Johnson-Freyd); the property F conjecture on braid group images, open.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/CategoryTheory/Monoidal` (`Braided`, `Rigid`, `Linear.lean`, `Center.lean`), `Mathlib/RingTheory/HopfAlgebra`, `Mathlib/Algebra/Lie`. Fusion and modular categories are not in Mathlib; the main theorems are stated where the monoidal library allows.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
