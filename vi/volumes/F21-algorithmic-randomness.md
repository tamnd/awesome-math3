# F21 Algorithmic Randomness

Trang này bằng tiếng Anh: [English](../../volumes/F21-algorithmic-randomness.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F21

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 350 trang.

## Trước và sau

Đọc trước: [F5 Tính toán được](../volumes/F5-computability.md), [P3 Lý thuyết xác suất](../volumes/P3-probability-theory.md).

## Vì sao nên đọc

A sequence of coin flips is random when no algorithm can compress it, predict it or win money betting on it, and these three ideas give the same notion. That notion now proves classical theorems: theorems of analysis hold exactly at random points, and the dimension of a set reduces to the complexity of its points.

**Cột mốc.** The point-to-set principle of J. Lutz and N. Lutz (2018): the Hausdorff dimension of a set in $\mathbb{R}^n$ is the least, over all oracles, of the supremum of the effective dimensions of its points; with its first use, a new proof that every Kakeya set in the plane has Hausdorff dimension 2.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Algorithmic Randomness and Complexity](https://doi.org/10.1007/978-0-387-68441-3) - Rodney G. Downey và Denis R. Hirschfeldt, 2010, sách, Springer. A book on Kolmogorov complexity and randomness of reals, with Martin-Löf randomness, K-triviality, randomness and degrees, and effective dimension.
- [Computability and Randomness](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001) - André Nies, 2009, sách, Oxford University Press. A graduate text that joins computability and randomness, with prefix-free complexity, Martin-Löf randomness, lowness properties and the K-trivial sets.

## Các chương trong kế hoạch

1 Tests, compression and betting; 2 Prefix-free Kolmogorov complexity and the coding theorem; 3 Martin-Löf randomness and Schnorr's theorem; 4 Chaitin's Ω and left-c.e. reals; 5 Relative randomness and van Lambalgen's theorem; 6 Lowness and K-triviality; 7 Randomness and analysis: differentiability and density; 8 Randomness and ergodic theory: effective Birkhoff theorems; 9 Effective Hausdorff dimension and the point-to-set principle; 10 Kakeya and Furstenberg sets in the plane.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Computability and Randomness](https://doi.org/10.1093/acprof:oso/9780199230761.001.0001) - André Nies, 2009, sách, Oxford University Press. A graduate text that joins computability and randomness, with prefix-free complexity, Martin-Löf randomness, lowness properties and the K-trivial sets.
- [Algorithmic Randomness and Complexity](https://doi.org/10.1007/978-0-387-68441-3) - Rodney G. Downey và Denis R. Hirschfeldt, 2010, sách, Springer. A book on Kolmogorov complexity and randomness of reals, with Martin-Löf randomness, K-triviality, randomness and degrees, and effective dimension.
- [Randomness and differentiability](https://doi.org/10.1090/tran/6484) - Vasco Brattka, Joseph S. Miller và cs., 2016, bài báo (miễn phí), Transactions of the American Mathematical Society. Shows that a real is computably random if and only if every computable nondecreasing function is differentiable at it, with similar results for weak 2-randomness and Martin-Löf randomness.

## Nguồn trong kế hoạch

Downey and Hirschfeldt, Algorithmic Randomness and Complexity (2010); Nies, Computability and Randomness (2009); Li and Vitányi, An Introduction to Kolmogorov Complexity and Its Applications (2019).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **André Nies** - Các tập: [F21](../volumes/F21-algorithmic-randomness.md). Số công trình được trích dẫn: 2.

### Nghiên cứu gần đây trong kế hoạch

Randomness and differentiability (Brattka, Miller and Nies, 2016); the effective Birkhoff ergodic theorem for Martin-Löf random points (Bienvenu, Day, Hoyrup, Mezhirov and Shen, 2012); the solution of the covering problem for K-trivial sets through density randomness (Day and Miller, 2015); the point-to-set principle (J. Lutz and N. Lutz, 2018) and its uses for projection and Furstenberg-type theorems by N. Lutz, Stull and others; the books of Nies (2009) and Downey and Hirschfeldt (2010), which fixed the field.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Computability` (`Partrec.lean`, `RE.lean`, `TuringDegree.lean`), `Mathlib/MeasureTheory/Measure/Hausdorff.lean`, `Mathlib/Topology/MetricSpace/HausdorffDimension.lean`. Kolmogorov complexity and randomness are new work in math3-lean.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
