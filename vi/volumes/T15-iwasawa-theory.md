# T15 Iwasawa Theory

Trang này bằng tiếng Anh: [English](../../volumes/T15-iwasawa-theory.md).

[Awesome Math 3.0](../README.md) / [Lý thuyết số](../shelves/T-number-theory.md) / T15

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [T12 Galois Representations](../volumes/T12-galois-representations.md), [T16 Arithmetic of Elliptic Curves](../volumes/T16-arithmetic-of-elliptic-curves.md).

## Vì sao nên đọc

Class numbers in a tower of cyclotomic fields grow by a strict rule, and their p-parts are controlled by a p-adic L-function. The main conjecture says that an algebraic object, a Selmer group, and an analytic one, a p-adic L-function, carry the same information. This volume proves it for $\mathbb{Q}$ and takes you to the Euler systems that attack the Birch and Swinnerton-Dyer conjecture.

**Cột mốc.** The main conjecture of Iwasawa theory for $\mathbb{Q}$ (Mazur and Wiles, 1984): the characteristic ideal of the unramified Iwasawa module equals the ideal of the Kubota-Leopoldt p-adic L-function.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Cyclotomic Fields and Zeta Values](https://doi.org/10.1007/978-3-540-33069-1) - John Coates và R. Sujatha, 2006, sách, Springer. A short text that proves the main conjecture for the cyclotomic field of p-th roots of unity, with the Euler system of cyclotomic units.
- [Euler Systems](https://doi.org/10.1515/9781400865208) - Karl Rubin, 2000, sách, Princeton University Press. The general theory of Euler systems and how they bound Selmer groups, with the cyclotomic units, Stickelberger elements and Heegner points as examples.

## Các chương trong kế hoạch

1 $\mathbb{Z}_p$-extensions; 2 The Iwasawa algebra and its modules; 3 Iwasawa's growth formula for class numbers; 4 The Kubota-Leopoldt p-adic L-function; 5 The main conjecture; 6 The proof of Mazur and Wiles, in outline; 7 Euler systems (Kolyvagin, Rubin); 8 Iwasawa theory of elliptic curves; 9 The Ferrero-Washington theorem; 10 The main conjecture for elliptic curves (Kato; Skinner and Urban).

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Euler Systems](https://doi.org/10.1515/9781400865208) - Karl Rubin, 2000, sách, Princeton University Press. The general theory of Euler systems and how they bound Selmer groups, with the cyclotomic units, Stickelberger elements and Heegner points as examples.
- [Cyclotomic Fields and Zeta Values](https://doi.org/10.1007/978-3-540-33069-1) - John Coates và R. Sujatha, 2006, sách, Springer. A short text that proves the main conjecture for the cyclotomic field of p-th roots of unity, with the Euler system of cyclotomic units.
- [Class fields of abelian extensions of Q](https://doi.org/10.1007/BF01388599) - B. Mazur và A. Wiles, 1984, bài báo, Inventiones Mathematicae. The proof of the main conjecture of Iwasawa theory for Q, the milestone of the volume, by the geometry of modular curves.
- [The Iwasawa Main Conjectures for GL2](https://doi.org/10.1007/s00222-013-0448-1) - Christopher Skinner và Eric Urban, 2014, bài báo, Inventiones Mathematicae. Proves the main conjecture for modular forms of good ordinary reduction through Eisenstein congruences on the unitary group U(2,2).
- [On the Gross-Stark conjecture](https://doi.org/10.4007/annals.2018.188.3.3) - Samit Dasgupta, Mahesh Kakde và cs., 2018, bài báo, Annals of Mathematics. Proves the Gross-Stark conjecture on the leading term of p-adic L-functions of totally real fields at s = 0.

## Nguồn trong kế hoạch

Washington, Introduction to Cyclotomic Fields (1997); Coates and Sujatha, Cyclotomic Fields and Zeta Values (2006); Rubin, Euler Systems (2000).

### Nghiên cứu gần đây trong kế hoạch

The Iwasawa main conjecture for $\mathrm{GL}_2$ (Skinner and Urban, 2014); Euler systems for Rankin-Selberg convolutions (Kings, Loeffler and Zerbes, 2017) and for $\mathrm{GSp}_4$ (Loeffler and Zerbes), with new cases of the Birch and Swinnerton-Dyer conjecture for abelian surfaces; the Gross-Stark conjecture (Dasgupta, Kakde and Ventullo, 2018); Bhargava, Skinner and Zhang's use of the main conjecture to prove BSD for a positive proportion of curves (2014); the vanishing of the $\mu$-invariant for elliptic curves, open.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support: `Mathlib/NumberTheory/Cyclotomic`, `Mathlib/NumberTheory/Padics`, `Mathlib/RingTheory/PowerSeries`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
