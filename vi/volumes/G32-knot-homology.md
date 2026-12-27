# G32 Knot Homology

Trang này bằng tiếng Anh: [English](../../volumes/G32-knot-homology.md).

[Awesome Math 3.0](../README.md) / [Hình học và tôpô](../shelves/G-geometry-and-topology.md) / G32

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [G21 Gauge Theory](../volumes/G21-gauge-theory.md), [A10 Đại số đồng điều](../volumes/A10-homological-algebra.md).

## Vì sao nên đọc

The Jones polynomial is the Euler characteristic of a chain complex, and the homology of that complex knows more than the polynomial. This volume builds Khovanov homology and knot Floer homology, and you will use them to compute the slice genus of torus knots and to see why the Conway knot is not slice.

**Cột mốc.** Rasmussen's proof of the Milnor conjecture: the slice genus of the torus knot T(p,q) is (p-1)(q-1)/2, proved with the s-invariant from Khovanov homology.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Grid Homology for Knots and Links](https://doi.org/10.1090/surv/208) - Peter Ozsváth, András Stipsicz và cs., 2015, sách, American Mathematical Society. Builds knot Floer homology from grid diagrams by counting rectangles, proves its invariance by combinatorics, and uses the tau invariant to bound the slice genus, which gives chapters 5 and 6.
- [An Introduction to Knot Theory](https://doi.org/10.1007/978-1-4612-0691-0) - W. B. Raymond Lickorish, 1997, sách, Springer. A graduate text on knots and links with Seifert surfaces, the Jones, Alexander, Conway, HOMFLY and Kauffman polynomials, signatures and slice knots, surgery on S^3 and quantum invariants of 3-manifolds.

## Các chương trong kế hoạch

1 From the Jones polynomial to Khovanov homology; 2 Invariance under Reidemeister moves; 3 Lee's deformation and the Rasmussen invariant; 4 The slice genus of torus knots; 5 Grid homology: knot Floer homology made combinatorial; 6 What knot Floer homology detects: genus, fibredness and the τ invariant; 7 Khovanov-Rozansky homology and the HOMFLYPT polynomial; 8 Spectral sequences to Floer homologies; 9 Detection theorems: the unknot and the trefoils; 10 The Conway knot is not slice; 11 A stable homotopy type for Khovanov homology; 12 Skein lasagna modules and invariants of 4-manifolds.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [An Introduction to Knot Theory](https://doi.org/10.1007/978-1-4612-0691-0) - W. B. Raymond Lickorish, 1997, sách, Springer. A graduate text on knots and links with Seifert surfaces, the Jones, Alexander, Conway, HOMFLY and Kauffman polynomials, signatures and slice knots, surgery on S^3 and quantum invariants of 3-manifolds.
- [Grid Homology for Knots and Links](https://doi.org/10.1090/surv/208) - Peter Ozsváth, András Stipsicz và cs., 2015, sách, American Mathematical Society. Builds knot Floer homology from grid diagrams by counting rectangles, proves its invariance by combinatorics, and uses the tau invariant to bound the slice genus, which gives chapters 5 and 6.
- [On Khovanov's categorification of the Jones polynomial](https://arxiv.org/abs/math/0201043) - Dror Bar-Natan, 2002, bài báo (miễn phí), Algebraic & Geometric Topology. [doi](https://doi.org/10.2140/agt.2002.2.337). Explains Khovanov homology through the cube of resolutions, computes it by program for all prime knots up to 11 crossings, and shows that it separates knots that the Jones polynomial does not separate.
- [Khovanov homology and the slice genus](https://arxiv.org/abs/math/0402131) - Jacob Rasmussen, 2010, bài báo (miễn phí), Inventiones Mathematicae. [doi](https://doi.org/10.1007/s00222-010-0275-6). Defines the s-invariant from Lee's deformation of Khovanov homology and proves the Milnor conjecture on the slice genus of torus knots by combinatorics, which is the milestone of the volume.
- [The Conway knot is not slice](https://arxiv.org/abs/1808.02923) - Lisa Piccirillo, 2020, bài báo (miễn phí), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2020.191.2.5). Builds a knot with the same knot trace as the Conway knot and uses the Rasmussen invariant of that knot to prove that the Conway knot is not slice, which is chapter 10.

## Nguồn trong kế hoạch

Ozsváth, Stipsicz and Szabó, Grid Homology for Knots and Links (2015); Bar-Natan, On Khovanov's categorification of the Jones polynomial (2002); Lickorish, An Introduction to Knot Theory (1997).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [The Conway knot is not slice](https://arxiv.org/abs/1808.02923) - Lisa Piccirillo, 2020, bài báo (miễn phí), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2020.191.2.5). Builds a knot with the same knot trace as the Conway knot and uses the Rasmussen invariant of that knot to prove that the Conway knot is not slice, which is chapter 10.

### Nghiên cứu gần đây trong kế hoạch

Khovanov homology detects the unknot (Kronheimer and Mrowka, 2011) and the trefoils (Baldwin and Sivek, 2022). A combinatorial description of knot Floer homology (Manolescu, Ozsváth and Sarkar, 2009), and knot Floer homology detects fibred knots (Ni, 2007). A Khovanov stable homotopy type (Lipshitz and Sarkar, 2014). The Conway knot is not slice (Piccirillo, 2020). Skein lasagna modules (Morrison, Walker and Wedrich, 2022) and their use to detect an exotic pair of 4-manifolds (Ren and Willis, 2024). Open: does the Jones polynomial detect the unknot, and is every slice knot ribbon?

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
