# C15 General Relativity

Trang này bằng tiếng Anh: [English](../../volumes/C15-general-relativity.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C15

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [G8 Hình học Riemann](../volumes/G8-riemannian-geometry.md), [N9 Phương trình đạo hàm riêng](../volumes/N9-partial-differential-equations.md).

Đọc tiếp: [C40 Black Hole Stability](../volumes/C40-black-hole-stability.md).

## Vì sao nên đọc

General relativity describes gravity as the curvature of a Lorentzian manifold. This volume teaches the geometry, the exact solutions and the causal theory, and it treats the Einstein equations as a well-posed hyperbolic system.

**Cột mốc.** Local well-posedness of the Einstein equations (Choquet-Bruhat 1952) and the existence of a maximal globally hyperbolic development (Choquet-Bruhat and Geroch 1969).

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [The Cauchy Problem in General Relativity](https://doi.org/10.4171/053) - Hans Ringström, 2009, sách, European Mathematical Society. A text that proves local existence for the Einstein equations from the theory of nonlinear wave equations and builds the maximal globally hyperbolic development.
- [General Relativity and the Einstein Equations](https://doi.org/10.1093/acprof:oso/9780199230723.001.0001) - Yvonne Choquet-Bruhat, 2008, sách, Oxford University Press. A monograph by the founder of the Cauchy problem in general relativity, on the constraint equations, local well-posedness and the global hyperbolicity of solutions.
- [General Relativity](https://doi.org/10.7208/chicago/9780226870373.001.0001) - Robert M. Wald, 1984, sách, University of Chicago Press. A graduate text, with Lorentzian geometry, the Schwarzschild and Kerr solutions, cosmology, causal structure, the singularity theorems and the initial value formulation.
- [The Large Scale Structure of Space-Time](https://doi.org/10.1017/CBO9780511524646) - S. W. Hawking và G. F. R. Ellis, 1973, sách, Cambridge University Press. The monograph on the global causal structure of space-time, with full proofs of the singularity theorems of Penrose and Hawking and the Cauchy problem.

## Các chương trong kế hoạch

1 Special relativity; 2 Lorentzian geometry; 3 The Einstein equations; 4 The Schwarzschild solution; 5 The Kerr solution; 6 Cosmology and the FLRW models; 7 Causal structure; 8 The singularity theorems of Penrose and Hawking; 9 The constraint equations; 10 The Cauchy problem; 11 Gravitational waves; 12 The stability of Minkowski space in outline.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [The Large Scale Structure of Space-Time](https://doi.org/10.1017/CBO9780511524646) - S. W. Hawking và G. F. R. Ellis, 1973, sách, Cambridge University Press. The monograph on the global causal structure of space-time, with full proofs of the singularity theorems of Penrose and Hawking and the Cauchy problem.
- [General Relativity](https://doi.org/10.7208/chicago/9780226870373.001.0001) - Robert M. Wald, 1984, sách, University of Chicago Press. A graduate text, with Lorentzian geometry, the Schwarzschild and Kerr solutions, cosmology, causal structure, the singularity theorems and the initial value formulation.
- [General Relativity and the Einstein Equations](https://doi.org/10.1093/acprof:oso/9780199230723.001.0001) - Yvonne Choquet-Bruhat, 2008, sách, Oxford University Press. A monograph by the founder of the Cauchy problem in general relativity, on the constraint equations, local well-posedness and the global hyperbolicity of solutions.
- [The Cauchy Problem in General Relativity](https://doi.org/10.4171/053) - Hans Ringström, 2009, sách, European Mathematical Society. A text that proves local existence for the Einstein equations from the theory of nonlinear wave equations and builds the maximal globally hyperbolic development.
- [The global non-linear stability of the Kerr-de Sitter family of black holes](https://doi.org/10.4310/ACTA.2018.v220.n1.a1) - Peter Hintz và András Vasy, 2018, bài báo (miễn phí), Acta Mathematica. The paper that proves the nonlinear stability of slowly rotating Kerr-de Sitter black holes for the Einstein equations with a positive cosmological constant.
- [The linear stability of the Schwarzschild solution to gravitational perturbations](https://doi.org/10.4310/ACTA.2019.v222.n1.a1) - Mihalis Dafermos, Gustav Holzegel và cs., 2019, bài báo (miễn phí), Acta Mathematica. The paper that proves that solutions of the linearized Einstein equations around Schwarzschild decay to a linearized Kerr solution plus a pure gauge part.

## Nguồn trong kế hoạch

Wald, *General Relativity* (1984); Hawking and Ellis, *The Large Scale Structure of Space-Time* (1973); Choquet-Bruhat, *General Relativity and the Einstein Equations* (2009); Ringström, *The Cauchy Problem in General Relativity* (2009).

### Nghiên cứu gần đây trong kế hoạch

Klainerman and Szeftel, with Giorgi (2022), proved the nonlinear stability of Kerr for small angular momentum. Hintz and Vasy (2018) proved the stability of Kerr-de Sitter for small angular momentum. Dafermos, Holzegel and Rodnianski (2019) proved the linear stability of Schwarzschild. Dafermos and Luk (2017) proved the C^0 stability of the Kerr Cauchy horizon. Christodoulou (2009) proved that trapped surfaces form from regular data. LIGO observed gravitational waves in 2015, and Penrose received the Nobel Prize in 2020 for the singularity theorem.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Geometry/Manifold/Riemannian`; little support (no Lorentzian geometry).

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
