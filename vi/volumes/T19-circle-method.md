# T19 The Circle Method

Trang này bằng tiếng Anh: [English](../../volumes/T19-circle-method.md).

[Awesome Math 3.0](../README.md) / [Lý thuyết số](../shelves/T-number-theory.md) / T19

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [T3 Lý thuyết số giải tích](../volumes/T3-analytic-number-theory.md), [N13 Giải tích điều hòa](../volumes/N13-harmonic-analysis.md).

## Vì sao nên đọc

Is every odd number above 5 a sum of three primes? Is every large number a sum of a bounded number of $k$-th powers? Hardy and Littlewood answered such questions by Fourier analysis on the circle. The method was transformed in 2016 when decoupling, a tool from harmonic analysis, proved Vinogradov's mean value conjecture. This volume teaches the method and that turn.

**Cột mốc.** The theorem of Bourgain, Demeter and Guth (2016): the main conjecture in Vinogradov's mean value theorem holds in every degree.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Quantitative Arithmetic of Projective Varieties](https://doi.org/10.1007/978-3-0346-0129-0) - Timothy D. Browning, 2009, sách, Birkhäuser. Counts rational points of bounded height on projective varieties, with the dimension growth conjecture and the determinant method next to the circle method.
- [Analytic Methods for Diophantine Equations and Diophantine Inequalities](https://doi.org/10.1017/CBO9780511542893) - H. Davenport và T. D. Browning, 2005, sách, Cambridge University Press. The lectures of Davenport on the circle method for forms in many variables, edited by Browning with notes on later work.
- [The Hardy-Littlewood Method](https://doi.org/10.1017/CBO9780511470929) - R. C. Vaughan, 1997, sách, Cambridge University Press. The second edition of the text on the circle method, with Waring's problem, the ternary Goldbach problem and Vinogradov's mean value theorem.

## Các chương trong kế hoạch

1 Waring's problem and the Hardy-Littlewood method; 2 Weyl sums and Weyl differencing; 3 Major arcs and the singular series; 4 Vinogradov's three primes theorem; 5 Vinogradov's mean value theorem: the classical bounds; 6 Efficient congruencing; 7 Decoupling for the moment curve; 8 Waring's problem today; 9 Forms in many variables and Birch's theorem; 10 The delta method and quadratic forms in four variables; 11 Helfgott's proof of the ternary Goldbach conjecture; 12 Counting rational points on hypersurfaces.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [The Hardy-Littlewood Method](https://doi.org/10.1017/CBO9780511470929) - R. C. Vaughan, 1997, sách, Cambridge University Press. The second edition of the text on the circle method, with Waring's problem, the ternary Goldbach problem and Vinogradov's mean value theorem.
- [Analytic Methods for Diophantine Equations and Diophantine Inequalities](https://doi.org/10.1017/CBO9780511542893) - H. Davenport và T. D. Browning, 2005, sách, Cambridge University Press. The lectures of Davenport on the circle method for forms in many variables, edited by Browning with notes on later work.
- [Quantitative Arithmetic of Projective Varieties](https://doi.org/10.1007/978-3-0346-0129-0) - Timothy D. Browning, 2009, sách, Birkhäuser. Counts rational points of bounded height on projective varieties, with the dimension growth conjecture and the determinant method next to the circle method.
- [Cubic forms in 14 variables](https://doi.org/10.1007/s00222-007-0062-1) - D. R. Heath-Brown, 2007, bài báo, Inventiones Mathematicae. Proves that every cubic form with rational coefficients in 14 variables has a nontrivial rational zero, by the circle method.
- [The ternary Goldbach conjecture is true](https://arxiv.org/abs/1312.7748) - H. A. Helfgott, 2013, bản thảo (miễn phí). The proof that every odd number greater than 5 is the sum of three primes, by the circle method with explicit estimates and a computer check.

## Nguồn trong kế hoạch

Vaughan, The Hardy-Littlewood Method (1997); Davenport, Analytic Methods for Diophantine Equations and Diophantine Inequalities (2005); Browning, Quantitative Arithmetic of Projective Varieties (2009).

### Nghiên cứu gần đây trong kế hoạch

The main conjecture in Vinogradov's mean value theorem, by decoupling (Bourgain, Demeter and Guth, 2016) and, for degree 3 and then all degrees, by efficient congruencing (Wooley); the ternary Goldbach conjecture (Helfgott, 2013); quadratic forms and systems of forms in many variables (Myerson); cubic forms in 14 variables (Heath-Brown, 2007); the dimension growth conjecture for rational points on hypersurfaces; the binary Goldbach conjecture, open.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support: `Mathlib/Analysis/Fourier`, `Mathlib/NumberTheory/SumFourSquares.lean`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
