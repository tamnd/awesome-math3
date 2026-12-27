# N52 Harmonic Measure and Rectifiability

Trang này bằng tiếng Anh: [English](../../volumes/N52-harmonic-measure-rectifiability.md).

[Awesome Math 3.0](../README.md) / [Giải tích](../shelves/N-analysis.md) / N52

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [N20 Lý thuyết độ đo hình học](../volumes/N20-geometric-measure-theory.md), [N29 Geometric Function Theory](../volumes/N29-geometric-function-theory.md).

## Vì sao nên đọc

Which sets support the harmonic measure of a domain, and which sets are removable for bounded analytic functions? Both questions turn out to depend on rectifiability. The theory of singular integrals on rough sets, built by David and Semmes, answered Painlevé's problem and characterized when harmonic measure sees surface measure.

**Cột mốc.** Tolsa's theorem (Acta Mathematica, 2003): analytic capacity is semiadditive and comparable to a capacity defined by Menger curvature, which solves Painlevé's problem.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Analytic Capacity, the Cauchy Transform, and Non-homogeneous Calderón-Zygmund Theory](https://doi.org/10.1007/978-3-319-00596-6) - Xavier Tolsa, 2014, sách, Birkhäuser. Gives the solution of the Painlevé problem, with curvature of measures, the T(b) theorem for non-doubling measures and the semiadditivity of analytic capacity.
- [Harmonic Measure](https://doi.org/10.1017/CBO9780511546617) - John B. Garnett và Donald E. Marshall, 2005, sách, Cambridge University Press. A graduate text on harmonic measure in plane domains, with extremal distance, the theorems of Makarov and Jones and Wolff, and many exercises.

## Các chương trong kế hoạch

1 Harmonic measure in the plane and Makarov's theorem; 2 The dimension of harmonic measure; 3 Uniform rectifiability; 4 Singular integrals on rectifiable sets; 5 Analytic capacity and Painlevé's problem; 6 Menger curvature and Tolsa's theorem; 7 Jones's traveling salesman theorem; 8 The Riesz transform and rectifiability; 9 Rectifiability of harmonic measure; 10 Elliptic measure and A_∞; 11 The Dirichlet problem in rough domains; 12 The David-Semmes problem in higher codimension.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Harmonic Measure](https://doi.org/10.1017/CBO9780511546617) - John B. Garnett và Donald E. Marshall, 2005, sách, Cambridge University Press. A graduate text on harmonic measure in plane domains, with extremal distance, the theorems of Makarov and Jones and Wolff, and many exercises.
- [Analytic Capacity, the Cauchy Transform, and Non-homogeneous Calderón-Zygmund Theory](https://doi.org/10.1007/978-3-319-00596-6) - Xavier Tolsa, 2014, sách, Birkhäuser. Gives the solution of the Painlevé problem, with curvature of measures, the T(b) theorem for non-doubling measures and the semiadditivity of analytic capacity.
- [On the uniform rectifiability of AD-regular measures with bounded Riesz transform operator: the case of codimension 1](https://arxiv.org/abs/1212.5229) - Fedor Nazarov, Xavier Tolsa và cs., 2014, bài báo (miễn phí), Acta Mathematica. [doi](https://doi.org/10.1007/s11511-014-0120-7). Proves that an AD-regular measure of codimension 1 with a bounded Riesz transform is uniformly rectifiable, the codimension 1 case of the David-Semmes problem.
- [Rectifiability of harmonic measure](https://arxiv.org/abs/1509.06294) - Jonas Azzam, Steve Hofmann và cs., 2016, bài báo (miễn phí), Geometric and Functional Analysis. [doi](https://doi.org/10.1007/s00039-016-0371-x). Proves that harmonic measure is rectifiable on any boundary set where it is absolutely continuous with respect to Hausdorff measure, in all dimensions.

## Nguồn trong kế hoạch

Garnett and Marshall, *Harmonic Measure* (2005); David and Semmes, *Analysis of and on Uniformly Rectifiable Sets* (1993); Tolsa, *Analytic Capacity, the Cauchy Transform, and Non-homogeneous Calderón-Zygmund Theory* (2014); Mattila, *Geometry of Sets and Measures in Euclidean Spaces* (1995).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Xavier Tolsa** - Các tập: [N20](../volumes/N20-geometric-measure-theory.md), [N52](../volumes/N52-harmonic-measure-rectifiability.md). Số công trình được trích dẫn: 5.
- **Alexander Volberg** - Các tập: [N52](../volumes/N52-harmonic-measure-rectifiability.md). Số công trình được trích dẫn: 2.

### Nghiên cứu gần đây trong kế hoạch

Hofmann and Martell (2014): uniform rectifiability and harmonic measure. Nazarov, Tolsa and Volberg (Acta Mathematica, 2014): boundedness of the Riesz transform implies rectifiability in codimension 1. Azzam, Hofmann, Martell, Mayboroda, Mourgoglou, Tolsa and Volberg (GAFA, 2016): rectifiability of harmonic measure. Azzam, Hofmann, Martell, Mourgoglou and Tolsa (Inventiones, 2020): a geometric characterization of the domains where harmonic measure satisfies A_∞. Hofmann, Martell, Mayboroda, Toro and Zhao: the converse to the Dahlberg-Kenig-Pipher theorem for elliptic measure. As of December 2026 no refereed proof is known for the David-Semmes problem in higher codimension; a preprint of OpenAI of September 2026 claims a positive answer for the Riesz transform.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/MeasureTheory/Measure/Hausdorff.lean`; little support for rectifiability and harmonic measure.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
