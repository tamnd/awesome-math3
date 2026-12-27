# F13 Proof Theory

Trang này bằng tiếng Anh: [English](../../volumes/F13-proof-theory.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F13

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [F3 Lý thuyết tập hợp](../volumes/F3-set-theory.md), [F5 Tính toán được](../volumes/F5-computability.md), [F7 Lý thuyết kiểu](../volumes/F7-type-theory.md).

Đọc tiếp: [F20 Reverse Mathematics](../volumes/F20-reverse-mathematics.md), [F22 Proof Mining](../volumes/F22-proof-mining.md).

## Vì sao nên đọc

Gödel showed that arithmetic cannot prove its own consistency; Gentzen then measured exactly what it lacks, an induction up to the ordinal $\varepsilon_0$. Proof theory turns proofs into objects you can transform and measure, and from that finds the true strength of a theory, the functions it can prove total, and the bounds hidden in its proofs. It opens F20 and F22.

**Cột mốc.** Gentzen's theorem: Peano arithmetic proves transfinite induction up to each ordinal below $\varepsilon_0$ but not up to $\varepsilon_0$; so PA is consistent relative to that induction, and its provably total functions are those dominated by the fast-growing hierarchy below $\varepsilon_0$.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Proof Theory: The First Step into Impredicativity](https://doi.org/10.1007/978-3-540-69319-2) - Wolfram Pohlers, 2009, sách, Springer. A course in ordinal analysis, from the ordinal of Peano arithmetic to the first impredicative theory, the theory of one inductive definition.
- **Proof Theory** - Gaisi Takeuti, 1987, sách, North-Holland. A text on Gentzen's sequent calculus, cut elimination and the consistency proof of arithmetic with ordinals, with appendices by Kreisel, Pohlers, Simpson and Feferman.

## Các chương trong kế hoạch

1 Hilbert's program and what remains of it; 2 Cut elimination for first-order logic and Herbrand's theorem; 3 Ordinal notations up to $\varepsilon_0$; 4 Gentzen's consistency proof for Peano arithmetic; 5 Provably total functions and the fast-growing hierarchy; 6 True statements that PA cannot prove: Goodstein, Kirby-Paris hydras, Paris-Harrington; 7 Gödel's Dialectica interpretation and realizability; 8 Fragments of arithmetic: $I\Sigma_n$ and primitive recursive arithmetic; 9 Bounded arithmetic and polynomial time; 10 Subsystems of second-order arithmetic: a first look at reverse mathematics; 11 Predicativity: the Feferman-Schütte ordinal $\Gamma_0$ and $\mathrm{ATR}_0$; 12 Ordinal analysis beyond predicativity, in outline.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- **Proof Theory** - Gaisi Takeuti, 1987, sách, North-Holland. A text on Gentzen's sequent calculus, cut elimination and the consistency proof of arithmetic with ordinals, with appendices by Kreisel, Pohlers, Simpson and Feferman.
- [Proof Theory: The First Step into Impredicativity](https://doi.org/10.1007/978-3-540-69319-2) - Wolfram Pohlers, 2009, sách, Springer. A course in ordinal analysis, from the ordinal of Peano arithmetic to the first impredicative theory, the theory of one inductive definition.
- [Pi^1_1-Comprehension as a Well-Ordering Principle](https://doi.org/10.1016/j.aim.2019.106767) - Anton Freund, 2019, bài báo (miễn phí), Advances in Mathematics. Proves that Pi-1-1 comprehension is equivalent to a well-ordering principle on dilators, the result that the plan of F13 names.

## Nguồn trong kế hoạch

Takeuti, Proof Theory (1987); Troelstra and Schwichtenberg, Basic Proof Theory (2000); Pohlers, Proof Theory: The First Step into Impredicativity (2009).

### Nghiên cứu gần đây trong kế hoạch

Kohlenbach's proof mining, which extracts explicit rates from proofs in analysis (F22); the study of well-ordering principles, with Freund's equivalence of $\Pi^1_1$ comprehension with a higher well-ordering principle; ordinal analyses beyond $\Pi^1_1$ comprehension (Rathjen, Arai), still not complete for full second-order arithmetic; lower bounds in proof complexity and their link to bounded arithmetic; the formal termination proof of the hydra game in Mathlib.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/SetTheory/Ordinal` (`CantorNormalForm.lean`, `Veblen.lean`, `FundamentalSequence.lean`, `Notation.lean`), `Mathlib/Logic/Hydra.lean`, `Mathlib/Computability/Primrec`, `Mathlib/Computability/Ackermann.lean`. Sequent calculi and Gentzen's proof are new work in math3-lean.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
