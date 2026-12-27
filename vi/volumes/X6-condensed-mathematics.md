# X6 Condensed Mathematics

Trang này bằng tiếng Anh: [English](../../volumes/X6-condensed-mathematics.md).

[Awesome Math 3.0](../README.md) / [Hướng nghiên cứu mới](../shelves/X-frontiers.md) / X6

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [A10 Đại số đồng điều](../volumes/A10-homological-algebra.md), [N7 Giải tích hàm](../volumes/N7-functional-analysis.md), [G13 Lược đồ](../volumes/G13-schemes.md).

## Vì sao nên đọc

Topological abelian groups do not form an abelian category, so homological algebra and functional analysis never fit together. Clausen and Scholze replace topological spaces by condensed sets, which fixes this, and then build analytic geometry over the real numbers and the $p$-adic numbers on one footing. Its central theorem was the first research result checked in Lean within two years.

**Cột mốc.** The main theorem of liquid vector spaces (Clausen and Scholze), checked in Lean by the liquid tensor experiment in 2022: for $0 < p' < p \leq 1$, a profinite set $S$ and a $p$-Banach space $V$, $\operatorname{Ext}^i(\mathcal{M}_{p'}(S), V) = 0$ for all $i \geq 1$.

## Các chương trong kế hoạch

1 What goes wrong with topological abelian groups; 2 Profinite sets and extremally disconnected sets; 3 Condensed sets; 4 Condensed abelian groups and their homological algebra; 5 Solid modules; 6 Liquid vector spaces; 7 The liquid tensor experiment (Lean, completed in 2022); 8 Analytic rings; 9 Light condensed sets; 10 A first look at analytic stacks.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Lectures on Condensed Mathematics](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf) - Peter Scholze, 2019, bài giảng (miễn phí), University of Bonn. Notes of the Bonn course of summer 2019, with results joint with Dustin Clausen, that define condensed sets and condensed abelian groups and develop solid modules, for chapters 1 to 5.
- [Lectures on Analytic Geometry](https://people.mpim-bonn.mpg.de/scholze/Analytic.pdf) - Peter Scholze, 2020, bài giảng (miễn phí), University of Bonn. Notes of the Bonn course of winter 2019/20, with results joint with Dustin Clausen, that develop liquid vector spaces, analytic rings and the main theorem that the liquid tensor experiment checked, for chapters 6 to 8.
- [Condensed Mathematics and Complex Geometry](https://people.mpim-bonn.mpg.de/scholze/Complex.pdf) - Dustin Clausen và Peter Scholze, 2022, bài giảng (miễn phí), University of Bonn. Notes of the course of summer 2022 that apply liquid vector spaces to complex analytic geometry and holomorphic functions, and continue the analytic rings of chapter 8 toward the analytic stacks of chapter 10.

## Nguồn trong kế hoạch

Scholze, Lectures on Condensed Mathematics (2019); Scholze, Lectures on Analytic Geometry (2020); Clausen and Scholze, Condensed Mathematics and Complex Geometry (lecture notes, 2022).

## Khóa học

- [V5A2 Condensed Mathematics](https://people.mpim-bonn.mpg.de/scholze/teaching.html) - Universität Bonn, Peter Scholze, Summer 2019, bài giảng (miễn phí). The teaching page links the lecture notes of the first course on condensed mathematics, which start from condensed sets and condensed abelian groups.
- [V5A3 Condensed Mathematics and Complex Geometry](https://people.mpim-bonn.mpg.de/scholze/Course%20Summer%2022.html) - Universität Bonn, Dustin Clausen và Peter Scholze, Summer 2022, bài giảng (miễn phí). Lecture notes on liquid vector spaces and their use for proofs of finiteness of coherent cohomology, Serre duality and Hirzebruch-Riemann-Roch on compact complex manifolds.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [Peter Scholze](https://people.mpim-bonn.mpg.de/scholze/) - Sinh năm 1987, Arithmetic geometry. Defined perfectoid fields and spaces and their tilts, and set the challenge of the liquid tensor experiment in Lean. Các tập: [A10](../volumes/A10-homological-algebra.md), [A21](../volumes/A21-representations-of-p-adic-groups.md), [A33](../volumes/A33-trace-methods.md), [G13](../volumes/G13-schemes.md), [G14](../volumes/G14-cohomology-of-schemes.md), [T5](../volumes/T5-local-fields.md), [T8](../volumes/T8-diophantine-approximation.md), [T14](../volumes/T14-p-adic-hodge-theory.md) và 2 tập khác. Số công trình được trích dẫn: 13.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Condensed Mathematics and Complex Geometry](https://people.mpim-bonn.mpg.de/scholze/Complex.pdf) - Dustin Clausen và Peter Scholze, 2022, bài giảng (miễn phí), University of Bonn. Notes of the course of summer 2022 that apply liquid vector spaces to complex analytic geometry and holomorphic functions, and continue the analytic rings of chapter 8 toward the analytic stacks of chapter 10.
- [Lectures on Analytic Geometry](https://people.mpim-bonn.mpg.de/scholze/Analytic.pdf) - Peter Scholze, 2020, bài giảng (miễn phí), University of Bonn. Notes of the Bonn course of winter 2019/20, with results joint with Dustin Clausen, that develop liquid vector spaces, analytic rings and the main theorem that the liquid tensor experiment checked, for chapters 6 to 8.

### Nghiên cứu gần đây trong kế hoạch

The lectures of Scholze on condensed mathematics (2019) and on analytic geometry (2020), and of Clausen and Scholze on complex geometry (2022); pyknotic sets (Barwick and Haine, 2019), a variant built on the same site; the completion of the liquid tensor experiment in July 2022; light condensed sets and the course on analytic stacks of Clausen and Scholze (2023 to 2024); condensed sets, light condensed sets and solid modules in Mathlib.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Condensed` (`Light`, `Solid.lean`, `Discrete`), `Mathlib/Topology/Category` (`Profinite`, `LightProfinite`, `Stonean`), `Mathlib/CategoryTheory/Sites`. The milestone was proved in Lean 3 by the liquid tensor experiment and ported in part.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
