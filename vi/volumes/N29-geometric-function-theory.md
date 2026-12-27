# N29 Geometric Function Theory

Trang này bằng tiếng Anh: [English](../../volumes/N29-geometric-function-theory.md).

[Awesome Math 3.0](../README.md) / [Giải tích](../shelves/N-analysis.md) / N29

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [N13 Giải tích điều hòa](../volumes/N13-harmonic-analysis.md).

Đọc tiếp: [N39 Rational Approximation](../volumes/N39-rational-approximation.md), [N41 Holomorphic Dynamics](../volumes/N41-holomorphic-dynamics.md), [N52 Harmonic Measure and Rectifiability](../volumes/N52-harmonic-measure-rectifiability.md).

## Vì sao nên đọc

This volume returns to complex analysis with the tools of measure and harmonic analysis. It studies the geometry of conformal and quasiconformal maps, the potential theory that measures sets, and the value distribution of entire functions. These are the tools of holomorphic dynamics, Teichmüller theory and random conformal geometry.

**Cột mốc.** The measurable Riemann mapping theorem of Ahlfors and Bers: each measurable Beltrami coefficient with norm less than 1 is the dilatation of a quasiconformal map of the plane.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Lectures on Quasiconformal Mappings](https://doi.org/10.1090/ulect/038) - Lars V. Ahlfors, 2006, sách, American Mathematical Society. A short course on quasiconformal maps, with the measurable Riemann mapping theorem and Teichmüller spaces, and new chapters on their later uses in dynamics.
- [Harmonic Measure](https://doi.org/10.1017/CBO9780511546617) - John B. Garnett và Donald E. Marshall, 2005, sách, Cambridge University Press. A graduate text on harmonic measure in plane domains, with extremal distance, the theorems of Makarov and Jones and Wolff, and many exercises.
- [Potential Theory in the Complex Plane](https://doi.org/10.1017/CBO9780511623776) - Thomas Ransford, 1995, sách, Cambridge University Press. A first text on potential theory in the plane, with subharmonic functions, the Dirichlet problem, capacity and harmonic measure, and their uses in complex analysis.
- [Boundary Behaviour of Conformal Maps](https://doi.org/10.1007/978-3-662-02770-7) - Christian Pommerenke, 1992, sách, Springer. Studies how a conformal map of the disk behaves at the boundary, with quasidisks, John domains, harmonic measure and the integral means spectrum.

## Các chương trong kế hoạch

1 Subharmonic functions; 2 The Dirichlet problem and Perron's method; 3 Harmonic measure; 4 Logarithmic capacity and transfinite diameter; 5 Potential theory in ℝ^n and Wiener's test; 6 Boundary behaviour of conformal maps and prime ends; 7 Hardy spaces of the disc and inner-outer factorization; 8 Univalent functions and de Branges' theorem; 9 Extremal length; 10 Quasiconformal maps; 11 The measurable Riemann mapping theorem; 12 Nevanlinna theory.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Boundary Behaviour of Conformal Maps](https://doi.org/10.1007/978-3-662-02770-7) - Christian Pommerenke, 1992, sách, Springer. Studies how a conformal map of the disk behaves at the boundary, with quasidisks, John domains, harmonic measure and the integral means spectrum.
- [Potential Theory in the Complex Plane](https://doi.org/10.1017/CBO9780511623776) - Thomas Ransford, 1995, sách, Cambridge University Press. A first text on potential theory in the plane, with subharmonic functions, the Dirichlet problem, capacity and harmonic measure, and their uses in complex analysis.
- [Harmonic Measure](https://doi.org/10.1017/CBO9780511546617) - John B. Garnett và Donald E. Marshall, 2005, sách, Cambridge University Press. A graduate text on harmonic measure in plane domains, with extremal distance, the theorems of Makarov and Jones and Wolff, and many exercises.
- [Lectures on Quasiconformal Mappings](https://doi.org/10.1090/ulect/038) - Lars V. Ahlfors, 2006, sách, American Mathematical Society. A short course on quasiconformal maps, with the measurable Riemann mapping theorem and Teichmüller spaces, and new chapters on their later uses in dynamics.

## Nguồn trong kế hoạch

Garnett and Marshall, *Harmonic Measure* (2005); Pommerenke, *Boundary Behaviour of Conformal Maps* (1992); Ahlfors, *Lectures on Quasiconformal Mappings* (2nd edition, 2006); Ransford, *Potential Theory in the Complex Plane* (1995).

### Nghiên cứu gần đây trong kế hoạch

Bishop (Acta Mathematica, 2015) introduced quasiconformal folding to build entire functions with given properties. Nazarov, Tolsa and Volberg (Acta Mathematica, 2014) proved that boundedness of the Riesz transform implies rectifiability in codimension 1. Azzam, Hofmann, Martell, Mayboroda, Mourgoglou, Tolsa and Volberg (GAFA, 2016) proved that absolute continuity of harmonic measure with respect to surface measure implies rectifiability.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/Complex/Harmonic`, `Mathlib/Analysis/Complex/Poisson.lean`, `Mathlib/Analysis/Complex/JensenFormula.lean`, `Mathlib/Analysis/Complex/ValueDistribution` (first and second main theorems), `Mathlib/Analysis/Complex/PhragmenLindelof.lean`; little support for capacity and quasiconformal maps.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
