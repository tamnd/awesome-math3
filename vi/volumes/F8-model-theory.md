# F8 Lý thuyết mô hình

Trang này bằng tiếng Anh: [English](../../volumes/F8-model-theory.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F8

Sau đại học. Trạng thái: đang viết. Độ dài: 450 trang. Đã viết 0 trong số 13 chương.

## Đọc tập này

- [Đọc trực tuyến](https://math3.tamnd.com/vi/read/f8/) - Tập sách trên trang web, theo từng chương.

## Trước và sau

Đọc trước: [F2 Logic](../volumes/F2-logic.md), [F3 Lý thuyết tập hợp](../volumes/F3-set-theory.md), [A5 Lý thuyết Galois](../volumes/A5-galois-theory.md).

Đọc tiếp: [F18 O-Minimality and Diophantine Geometry](../volumes/F18-o-minimality.md), [F19 Stability and Neostability](../volumes/F19-neostability.md).

## Vì sao nên đọc

Model theory studies the sets that a first-order formula can define, and from that it proves theorems in algebra and geometry: an injective polynomial map from $\mathbb{C}^n$ to itself is onto, and every first-order fact about $\mathbb{C}$ is true in algebraically closed fields of large characteristic. It opens the research fields F18 and F19.

**Cột mốc.** Morley's categoricity theorem: a countable theory that has exactly one model of some uncountable size has exactly one model of every uncountable size.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [A Course in Model Theory](https://doi.org/10.1017/CBO9781139015417) - Katrin Tent và Martin Ziegler, 2012, sách, Cambridge University Press. A short graduate course that covers the basics of model theory and then goes on to stability, forking and Morley rank, for both F8 and F19.
- [Model Theory: An Introduction](https://doi.org/10.1007/b98860) - David Marker, 2002, sách, Springer. A first graduate text that goes from compactness and quantifier elimination for algebraically closed and real closed fields to types, countable models and Morley's categoricity theorem.
- [Model Theory](https://doi.org/10.1017/CBO9780511551574) - Wilfrid Hodges, 1993, sách, Cambridge University Press. A large reference book on model theory, with full proofs of the constructions of models such as ultraproducts, back and forth, and saturated models.

## Các chương trong kế hoạch

1 Structures, theories and elementary maps; 2 Compactness and its first uses; 3 Ultraproducts and Łoś's theorem; 4 Quantifier elimination; 5 Algebraically closed fields, the Lefschetz principle and the Ax-Grothendieck theorem; 6 Real closed fields and Tarski's theorem; 7 Types, saturation and homogeneous models; 8 Omitting types and countable models; 9 Fraïssé limits and the random graph; 10 Morley rank and totally transcendental theories; 11 Morley's categoricity theorem; 12 Stability and forking; 13 O-minimal structures and cell decomposition.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Model Theory](https://doi.org/10.1017/CBO9780511551574) - Wilfrid Hodges, 1993, sách, Cambridge University Press. A large reference book on model theory, with full proofs of the constructions of models such as ultraproducts, back and forth, and saturated models.
- [Model Theory: An Introduction](https://doi.org/10.1007/b98860) - David Marker, 2002, sách, Springer. A first graduate text that goes from compactness and quantifier elimination for algebraically closed and real closed fields to types, countable models and Morley's categoricity theorem.
- [A Course in Model Theory](https://doi.org/10.1017/CBO9781139015417) - Katrin Tent và Martin Ziegler, 2012, sách, Cambridge University Press. A short graduate course that covers the basics of model theory and then goes on to stability, forking and Morley rank, for both F8 and F19.

## Nguồn trong kế hoạch

Marker, Model Theory: An Introduction (2002); Tent and Ziegler, A Course in Model Theory (2012); Hodges, Model Theory (1993).

## Khóa học

- [C1.1 Model Theory](https://courses.maths.ox.ac.uk/course/view.php?id=6128) - University of Oxford, Jamshid Derakhshan, Michaelmas 2025, bài giảng, bài tập (miễn phí). Lecture notes and four problem sheets on compactness, ultraproducts, types and saturation, omitting types, the Ryll-Nardzewski theorem, model completeness and quantifier elimination, with algebraically and real closed fields as the main examples.

## Nghiên cứu gần đây trong kế hoạch

Hrushovski's model-theoretic study of approximate subgroups (2012), which led to the structure theorem for approximate groups of Breuillard, Green and Tao (2012); Pila's proof of the André-Oort conjecture for products of modular curves through o-minimality (2011); the Ax-Schanuel theorem for Shimura varieties of Mok, Pila and Tsimerman (2019); the stable regularity lemma of Malliaris and Shelah (2014) and the distal regularity lemma of Chernikov and Starchenko; the non-archimedean tame topology of Hrushovski and Loeser (2016); the library of first-order logic in Mathlib, with compactness, ultraproducts, Fraïssé limits and the Lefschetz principle. F18 and F19 take these further.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/ModelTheory` (`Ultraproducts.lean`, `Satisfiability.lean`, `ElementaryMaps.lean`, `ElementarySubstructures.lean`, `Types.lean`, `Fraisse.lean`, `Algebra/Field/IsAlgClosed.lean` with the Lefschetz principle), `Mathlib/FieldTheory/AxGrothendieck.lean`. Morley rank and stability are not in Mathlib; they are stated with proofs where the library allows.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
