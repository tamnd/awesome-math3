# X11 Combinatorial Hodge Theory

Trang này bằng tiếng Anh: [English](../../volumes/X11-combinatorial-hodge-theory.md).

[Awesome Math 3.0](../README.md) / [Hướng nghiên cứu mới](../shelves/X-frontiers.md) / X11

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [D13 Posets, Lattices and Matroids](../volumes/D13-posets-lattices-matroids.md), [G15 Complex Geometry](../volumes/G15-complex-geometry.md), [A12 Geometric Representation Theory](../volumes/A12-geometric-representation-theory.md).

## Vì sao nên đọc

Many sequences in combinatorics are log-concave, and for decades nobody knew why. Huh and his coauthors showed that the reason is Hodge theory: the hard Lefschetz theorem and the Hodge-Riemann relations hold for rings built from matroids, with no variety behind them. The same idea, in the hands of Elias and Williamson, proved the positivity of Kazhdan-Lusztig polynomials for all Coxeter groups.

**Cột mốc.** The theorem of Adiprasito, Huh and Katz (2018): the Chow ring of every matroid satisfies Poincaré duality, the hard Lefschetz theorem and the Hodge-Riemann relations; as a corollary, the coefficients of the characteristic polynomial of a matroid form a log-concave sequence (the Heron-Rota-Welsh conjecture).

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Introduction to Soergel Bimodules](https://doi.org/10.1007/978-3-030-48826-0) - Ben Elias, Shotaro Makisumi và cs., 2020, sách, Springer. Teaches Soergel bimodules and their diagrammatic calculus from the start, and goes to the Hodge theoretic proof of Kazhdan-Lusztig positivity.

## Các chương trong kế hoạch

1 Log-concave sequences in combinatorics; 2 Matroids and their characteristic polynomials; 3 The Kähler package of a smooth projective variety; 4 Huh's proof of Read's conjecture for matroids realizable over a field; 5 Chow rings of matroids and Bergman fans; 6 The Kähler package for matroids (Adiprasito, Huh, Katz); 7 Lorentzian polynomials and Mason's conjecture; 8 Intersection cohomology of matroids and the top-heavy conjecture; 9 Kazhdan-Lusztig polynomials of matroids; 10 Soergel bimodules and the Hodge theory of Elias and Williamson; 11 Open problems.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Introduction to Soergel Bimodules](https://doi.org/10.1007/978-3-030-48826-0) - Ben Elias, Shotaro Makisumi và cs., 2020, sách, Springer. Teaches Soergel bimodules and their diagrammatic calculus from the start, and goes to the Hodge theoretic proof of Kazhdan-Lusztig positivity.
- [Hodge theory in combinatorics](https://arxiv.org/abs/1705.07960) - Matthew Baker, 2017, bài báo (miễn phí), Bulletin of the American Mathematical Society. [doi](https://doi.org/10.1090/bull/1599). An expository account of log-concavity for matroids, Huh's proof of Read's conjecture and the Kähler package of Adiprasito, Huh and Katz, for chapters 1 to 6.
- [Combinatorics and Hodge theory](https://ems.press/books/standalone/273/5393) - June Huh, 2023, bài báo hội nghị (miễn phí), International Congress of Mathematicians 2022. [doi](https://doi.org/10.4171/ICM2022/205). Huh's ICM lecture on Lorentzian polynomials and on the Hodge theory of matroids, with the top-heavy conjecture, for chapters 6 to 8.

## Nguồn trong kế hoạch

Baker, Hodge theory in combinatorics, Bull. AMS (2018); Huh, Combinatorics and Hodge theory (ICM 2022 proceedings); Elias, Makisumi, Thiel and Williamson, Introduction to Soergel Bimodules (2020).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Combinatorics and Hodge theory](https://ems.press/books/standalone/273/5393) - June Huh, 2023, bài báo hội nghị (miễn phí), International Congress of Mathematicians 2022. [doi](https://doi.org/10.4171/ICM2022/205). Huh's ICM lecture on Lorentzian polynomials and on the Hodge theory of matroids, with the top-heavy conjecture, for chapters 6 to 8.

### Nghiên cứu gần đây trong kế hoạch

Huh's proof of Read's conjecture for matroids realizable over a field of characteristic 0 (2012); the Kähler package for matroids (Adiprasito, Huh and Katz, 2018); Lorentzian polynomials (Brändén and Huh, 2020) and the proofs of the strongest form of Mason's conjecture by Anari, Liu, Oveis Gharan and Vinzant and by Brändén and Huh; Lagrangian geometry of matroids (Ardila, Denham and Huh, 2023); the singular Hodge theory of matroids and the top-heavy conjecture (Braden, Huh, Matherne, Proudfoot and Wang); the Hodge theory of Soergel bimodules (Elias and Williamson, 2014); Huh's Fields Medal (2022).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Combinatorics/Matroid`. Chow rings of matroids and Lorentzian polynomials are not in Mathlib; the log-concavity corollary can be stated, the Kähler package with a written reason.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
