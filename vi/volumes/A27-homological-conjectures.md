# A27 The Homological Conjectures

Trang này bằng tiếng Anh: [English](../../volumes/A27-homological-conjectures.md).

[Awesome Math 3.0](../README.md) / [Đại số](../shelves/A-algebra.md) / A27

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [A16 Cohen-Macaulay Rings](../volumes/A16-cohen-macaulay-rings.md), [T14 p-adic Hodge Theory](../volumes/T14-p-adic-hodge-theory.md).

## Vì sao nên đọc

In the 1970s Hochster stated a family of conjectures on local rings that all follow from one: the existence of big Cohen-Macaulay algebras. They were proved in characteristic $p$ by the Frobenius map, but mixed characteristic resisted for forty years, until perfectoid methods from arithmetic geometry settled them. This volume tells both proofs.

**Cột mốc.** The direct summand theorem (André, 2018): a regular ring is a direct summand, as a module, of every module-finite extension ring.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Cohen-Macaulay Rings](https://doi.org/10.1017/CBO9780511608681) - Winfried Bruns và H. Jürgen Herzog, 1998, sách, Cambridge University Press. A book on depth, Cohen-Macaulay and Gorenstein rings, canonical modules, Stanley-Reisner rings and Hilbert functions.
- [Topics in the Homological Theory of Modules over Commutative Rings](https://doi.org/10.1090/cbms/024) - Melvin Hochster, 1975, sách, American Mathematical Society. The lectures that set out the homological conjectures, with big Cohen-Macaulay modules and the reduction to characteristic p.

## Các chương trong kế hoạch

1 Hochster's homological conjectures and how they imply each other; 2 Frobenius and tight closure in characteristic $p$; 3 Big Cohen-Macaulay algebras in characteristic $p$; 4 The new intersection theorem; 5 Why mixed characteristic is hard; 6 Perfectoid rings and almost mathematics; 7 André's flatness lemma and the direct summand theorem; 8 Big Cohen-Macaulay algebras in mixed characteristic; 9 Bhatt's theorem on the absolute integral closure; 10 Singularities in mixed characteristic: perfectoid test ideals; 11 Serre's positivity conjecture and the minimal model program in mixed characteristic.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Topics in the Homological Theory of Modules over Commutative Rings](https://doi.org/10.1090/cbms/024) - Melvin Hochster, 1975, sách, American Mathematical Society. The lectures that set out the homological conjectures, with big Cohen-Macaulay modules and the reduction to characteristic p.
- [Cohen-Macaulay Rings](https://doi.org/10.1017/CBO9780511608681) - Winfried Bruns và H. Jürgen Herzog, 1998, sách, Cambridge University Press. A book on depth, Cohen-Macaulay and Gorenstein rings, canonical modules, Stanley-Reisner rings and Hilbert functions.
- [On the direct summand conjecture and its derived variant](https://doi.org/10.1007/s00222-017-0768-7) - Bhargav Bhatt, 2017, bài báo (miễn phí), Inventiones mathematicae. A short proof of the derived direct summand conjecture with perfectoid methods, which builds on the work of André.

## Nguồn trong kế hoạch

Hochster, Topics in the Homological Theory of Modules over Commutative Rings (1975); Bruns and Herzog, Cohen-Macaulay Rings (1998); Scholze, Perfectoid Spaces (2012).

### Nghiên cứu gần đây trong kế hoạch

André's proof of the direct summand conjecture and the existence of big Cohen-Macaulay algebras (2018); Bhatt's derived proof of the direct summand theorem (2018) and his theorem that the absolute integral closure of an excellent local domain of mixed characteristic is Cohen-Macaulay modulo $p$ (2020); perfectoid singularities and multiplier ideals in mixed characteristic (Ma and Schwede); the minimal model program for threefolds in mixed characteristic by Bhatt, Ma, Patakfalvi, Schwede, Tucker, Waldron and Witaszek. As of December 2026 no refereed proof is known of Serre's positivity conjecture for intersection multiplicities in ramified mixed characteristic; a preprint of OpenAI of September 2026 claims one.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support: `Mathlib/RingTheory/Perfectoid`, `Mathlib/RingTheory/WittVector`, `Mathlib/RingTheory/Regular`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
