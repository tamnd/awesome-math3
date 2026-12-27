# A31 Quantum Groups

Trang này bằng tiếng Anh: [English](../../volumes/A31-quantum-groups.md).

[Awesome Math 3.0](../README.md) / [Đại số](../shelves/A-algebra.md) / A31

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [A11 Algebraic Groups](../volumes/A11-algebraic-groups.md), [A20 Kac-Moody Algebras](../volumes/A20-kac-moody-algebras.md).

## Vì sao nên đọc

Deform the enveloping algebra of a Lie algebra by a parameter $q$ and you get a Hopf algebra with an R-matrix that solves the Yang-Baxter equation. At $q = 0$ its representations become combinatorics (crystals); its canonical basis has positivity that only geometry or categorification explains. This volume treats quantum groups as algebra; their tensor categories are on shelf F.

**Cột mốc.** The canonical basis: the negative part of a quantum group has a unique basis that is bar-invariant and congruent to a PBW basis modulo $q^{-1}$, and it agrees with Kashiwara's global crystal basis (Lusztig, 1990; Kashiwara, 1991).

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Introduction to Quantum Groups](https://doi.org/10.1007/978-0-8176-4717-9) - George Lusztig, 2010, sách, Birkhäuser Boston. The author's construction of the canonical basis and its properties in full detail; first printed in 1993.
- [Introduction to Quantum Groups and Crystal Bases](https://doi.org/10.1090/gsm/042) - Jin Hong và Seok-Jin Kang, 2002, sách, American Mathematical Society. Teaches Kashiwara's crystal bases with many examples, with Young tableaux realizations of crystals for the classical Lie algebras.
- [Lectures on Quantum Groups](https://doi.org/10.1090/gsm/006) - Jens Carsten Jantzen, 1995, sách, American Mathematical Society. A first course on the quantized enveloping algebras, with their representations, the PBW basis, the R-matrix and crystal bases.

## Các chương trong kế hoạch

1 Hopf algebras and the quantum plane; 2 $U_q(\mathfrak{sl}_2)$ and its representations; 3 Drinfeld-Jimbo quantum groups; 4 The quantum double and the universal R-matrix; 5 Braid group actions and PBW bases; 6 Lusztig's canonical basis; 7 Kashiwara's crystal bases and crystals; 8 Quantum groups at roots of unity; 9 Quantum affine algebras and their finite-dimensional representations; 10 KLR algebras and the categorification of quantum groups; 11 Canonical bases from categorification; 12 iquantum groups and their canonical bases.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Lectures on Quantum Groups](https://doi.org/10.1090/gsm/006) - Jens Carsten Jantzen, 1995, sách, American Mathematical Society. A first course on the quantized enveloping algebras, with their representations, the PBW basis, the R-matrix and crystal bases.
- [Introduction to Quantum Groups and Crystal Bases](https://doi.org/10.1090/gsm/042) - Jin Hong và Seok-Jin Kang, 2002, sách, American Mathematical Society. Teaches Kashiwara's crystal bases with many examples, with Young tableaux realizations of crystals for the classical Lie algebras.
- [Introduction to Quantum Groups](https://doi.org/10.1007/978-0-8176-4717-9) - George Lusztig, 2010, sách, Birkhäuser Boston. The author's construction of the canonical basis and its properties in full detail; first printed in 1993.
- [Canonical bases arising from quantized enveloping algebras](https://doi.org/10.1090/S0894-0347-1990-1035415-6) - G. Lusztig, 1990, bài báo, Journal of the American Mathematical Society. The paper that constructs the canonical basis of the negative part of a quantum group of simply laced type.
- [On crystal bases of the q-analogue of universal enveloping algebras](https://doi.org/10.1215/S0012-7094-91-06321-0) - M. Kashiwara, 1991, bài báo, Duke Mathematical Journal. Proves that crystal bases exist and builds the global crystal basis by the method of grand loop induction.

## Nguồn trong kế hoạch

Jantzen, Lectures on Quantum Groups (1996); Lusztig, Introduction to Quantum Groups (1993); Kassel, Quantum Groups (1995); Hong and Kang, Introduction to Quantum Groups and Crystal Bases (2002).

### Nghiên cứu gần đây trong kế hoạch

The categorification of quantum groups by Khovanov and Lauda (2009) and by Rouquier (2008), and the proof that indecomposable projective modules give the canonical basis in characteristic 0 (Varagnolo and Vasserot, 2011; Rouquier, 2012); categorification of tensor products (Webster); canonical bases for iquantum groups (Bao and Wang, 2018); generalized quantum affine Schur-Weyl duality (Kang, Kashiwara and Kim, 2018); cluster structures on categories of modules over quantum affine algebras (Hernandez and Leclerc, 2010).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support: `Mathlib/RingTheory/HopfAlgebra`, `Mathlib/CategoryTheory/Monoidal/Braided`, `Mathlib/Algebra/Lie`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
