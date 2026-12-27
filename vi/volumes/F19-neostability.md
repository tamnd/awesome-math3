# F19 Stability and Neostability

Trang này bằng tiếng Anh: [English](../../volumes/F19-neostability.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F19

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [F8 Lý thuyết mô hình](../volumes/F8-model-theory.md), [D7 Tổ hợp cực trị](../volumes/D7-extremal-combinatorics.md).

## Vì sao nên đọc

Shelah's dividing lines sort first-order theories by how wild their definable sets can be, and each tame class has a theory of independence. Since 2010 these classes have explained regularity lemmas in graph theory and the structure of approximate groups, so this volume is the meeting point of model theory and combinatorics.

**Cột mốc.** The stable regularity lemma of Malliaris and Shelah (2014): a finite graph with no induced half-graph of size $k$ has an $\varepsilon$-regular partition with no irregular pairs, into a number of parts polynomial in $1/\varepsilon$.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [A Guide to NIP Theories](https://doi.org/10.1017/CBO9781107415133) - Pierre Simon, 2015, sách (miễn phí), Cambridge University Press. An introduction to NIP (dependent) theories, with indiscernible sequences, honest definitions, invariant types, dp-rank and distal theories; the arXiv preprint is free.
- [A Course in Model Theory](https://doi.org/10.1017/CBO9781139015417) - Katrin Tent và Martin Ziegler, 2012, sách, Cambridge University Press. A short graduate course that covers the basics of model theory and then goes on to stability, forking and Morley rank, for both F8 and F19.
- [Geometric Stability Theory](https://doi.org/10.1093/oso/9780198534372.001.0001) - Anand Pillay, 1996, sách, Oxford University Press. A monograph on stable theories after Shelah, with forking, stable groups, regular types and the geometry of minimal types in the sense of Zilber and Hrushovski.

## Các chương trong kế hoạch

1 Shelah's dividing lines: stable, simple, NIP and NSOP1 theories; 2 Stable theories: forking, definability of types and stable groups; 3 Geometric stability: Zilber's trichotomy and Hrushovski's counterexamples; 4 Simple theories and the independence theorem; 5 NIP theories: VC dimension, honest definitions and Keisler measures; 6 Distal theories; 7 NSOP1 theories and Kim-independence; 8 Approximate subgroups through model theory; 9 Regularity lemmas for stable, NIP and distal graphs; 10 Valued fields and the tame topology of Hrushovski and Loeser; 11 Keisler's order; 12 Open problems.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [A Guide to NIP Theories](https://doi.org/10.1017/CBO9781107415133) - Pierre Simon, 2015, sách (miễn phí), Cambridge University Press. An introduction to NIP (dependent) theories, with indiscernible sequences, honest definitions, invariant types, dp-rank and distal theories; the arXiv preprint is free.
- [Geometric Stability Theory](https://doi.org/10.1093/oso/9780198534372.001.0001) - Anand Pillay, 1996, sách, Oxford University Press. A monograph on stable theories after Shelah, with forking, stable groups, regular types and the geometry of minimal types in the sense of Zilber and Hrushovski.
- [A Course in Model Theory](https://doi.org/10.1017/CBO9781139015417) - Katrin Tent và Martin Ziegler, 2012, sách, Cambridge University Press. A short graduate course that covers the basics of model theory and then goes on to stability, forking and Morley rank, for both F8 and F19.
- [Stable group theory and approximate subgroups](https://doi.org/10.1090/S0894-0347-2011-00708-X) - Ehud Hrushovski, 2012, bài báo (miễn phí), Journal of the American Mathematical Society. Proves the stabilizer theorem in a general first-order setting and uses it to show that approximate subgroups are close to finite subgroups or nilpotent-by-finite groups.

## Nguồn trong kế hoạch

Tent and Ziegler, A Course in Model Theory (2012); Simon, A Guide to NIP Theories (2015); Pillay, Geometric Stability Theory (1996).

### Nghiên cứu gần đây trong kế hoạch

Hrushovski's model theory of approximate subgroups (2012) and the structure theorem of Breuillard, Green and Tao (2012); the regularity lemma for stable graphs (Malliaris and Shelah, 2014) and for distal structures (Chernikov and Starchenko); Kim-independence in NSOP1 theories (Kaplan and Ramsey, 2020); the theorems of Malliaris and Shelah on Keisler's order, including that SOP2 theories are maximal (2016); the non-archimedean tame topology of Hrushovski and Loeser (2016); the question whether every NIP group has a good theory of generic types, open in general.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/ModelTheory`, `Mathlib/Combinatorics/SimpleGraph/Regularity` (Szemerédi's regularity lemma), `Mathlib/Combinatorics/Additive/ApproximateSubgroup.lean`. Stability and forking are not in Mathlib.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
