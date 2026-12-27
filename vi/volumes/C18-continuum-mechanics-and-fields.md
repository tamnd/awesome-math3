# C18 Continuum Mechanics and Fields

Trang này bằng tiếng Anh: [English](../../volumes/C18-continuum-mechanics-and-fields.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C18

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 500 trang.

## Trước và sau

Đọc trước: [N11 Phương trình eliptic](../volumes/N11-elliptic-equations.md), [C8 Cơ học cổ điển](../volumes/C8-classical-mechanics.md).

Đọc tiếp: [C20 Mathematics of the Earth and the Sky](../volumes/C20-mathematics-of-the-earth-and-the-sky.md), [C41 Mathematics of Materials](../volumes/C41-mathematics-of-materials.md), [C42 Electromagnetic Waves and Photonics](../volumes/C42-electromagnetic-waves-and-photonics.md).

## Vì sao nên đọc

Solids, fluids, heat and light obey field equations that come from balance laws and constitutive laws. This volume derives elasticity, fluid dynamics, thermodynamics and Maxwell's equations from a common frame and proves the first theorems on each, so that it is the graduate base for classes 74, 76, 78 and 80.

**Cột mốc.** Leray's theorem: the Navier-Stokes equations in three dimensions have global weak solutions that satisfy the energy inequality.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Mathematical Elasticity: Three-Dimensional Elasticity](https://doi.org/10.1137/1.9781611976786) - Philippe G. Ciarlet, 2021, sách, Society for Industrial and Applied Mathematics. A mathematical text on three-dimensional elasticity, with Cauchy's stress theorem, constitutive laws, Korn's inequality, linear elasticity and existence for nonlinear hyperelasticity.
- [The Mechanics and Thermodynamics of Continua](https://doi.org/10.1017/CBO9780511762956) - Morton E. Gurtin, Eliot Fried và cs., 2010, sách, Cambridge University Press. A graduate text that derives kinematics, balance laws, frame indifference and the second law in one frame, and applies them to fluids, elastic solids and plasticity.
- **Classical Electrodynamics** - John David Jackson, 1999, sách, Wiley. A graduate physics text on Maxwell's equations, with boundary value problems, waveguides, radiation, diffraction and special relativity.
- [A Mathematical Introduction to Fluid Mechanics](https://doi.org/10.1007/978-1-4612-0883-9) - Alexandre J. Chorin và Jerrold E. Marsden, 1993, sách, Springer. A short text that derives the Euler and Navier-Stokes equations, treats vorticity, Kelvin's theorem and boundary layers, and ends with gas dynamics and shocks.

## Các chương trong kế hoạch

1 Kinematics of deformation; 2 Balance laws and Cauchy's stress theorem; 3 Constitutive laws and frame indifference; 4 Linear elasticity and Korn's inequality; 5 Nonlinear hyperelasticity; 6 The Euler equations, vorticity and Kelvin's theorem; 7 The Navier-Stokes equations and Leray's theorem; 8 Waves, shocks and elastic waves; 9 Thermodynamics and the Clausius-Duhem inequality; 10 Heat conduction and the Stefan problem; 11 Maxwell's equations; 12 Optics: geometric optics, diffraction and the eikonal equation.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [A Mathematical Introduction to Fluid Mechanics](https://doi.org/10.1007/978-1-4612-0883-9) - Alexandre J. Chorin và Jerrold E. Marsden, 1993, sách, Springer. A short text that derives the Euler and Navier-Stokes equations, treats vorticity, Kelvin's theorem and boundary layers, and ends with gas dynamics and shocks.
- **Classical Electrodynamics** - John David Jackson, 1999, sách, Wiley. A graduate physics text on Maxwell's equations, with boundary value problems, waveguides, radiation, diffraction and special relativity.
- [The Mechanics and Thermodynamics of Continua](https://doi.org/10.1017/CBO9780511762956) - Morton E. Gurtin, Eliot Fried và cs., 2010, sách, Cambridge University Press. A graduate text that derives kinematics, balance laws, frame indifference and the second law in one frame, and applies them to fluids, elastic solids and plasticity.
- [Mathematical Elasticity: Three-Dimensional Elasticity](https://doi.org/10.1137/1.9781611976786) - Philippe G. Ciarlet, 2021, sách, Society for Industrial and Applied Mathematics. A mathematical text on three-dimensional elasticity, with Cauchy's stress theorem, constitutive laws, Korn's inequality, linear elasticity and existence for nonlinear hyperelasticity.
- [A proof of Onsager's conjecture](https://doi.org/10.4007/annals.2018.188.3.4) - Philip Isett, 2018, bài báo (miễn phí), Annals of Mathematics. The paper that builds, by convex integration, Hölder continuous weak solutions of the three-dimensional Euler equations with compact support in time that do not conserve energy.
- [Onsager's Conjecture for Admissible Weak Solutions](https://doi.org/10.1002/cpa.21781) - Tristan Buckmaster, Camillo De Lellis và cs., 2019, bài báo (miễn phí), Communications on Pure and Applied Mathematics. The paper that builds Hölder continuous weak solutions of the Euler equations whose energy strictly decreases, so that the dissipative case of Onsager's conjecture holds.

## Nguồn trong kế hoạch

Gurtin, Fried and Anand, *The Mechanics and Thermodynamics of Continua* (2010); Ciarlet, *Mathematical Elasticity I* (1988); Chorin and Marsden, *A Mathematical Introduction to Fluid Mechanics* (3rd edition, 1993); Jackson, *Classical Electrodynamics* (3rd edition, 1999).

### Nghiên cứu gần đây trong kế hoạch

Isett (2018) and Buckmaster, De Lellis, Székelyhidi and Vicol (2019) proved Onsager's conjecture on energy dissipation in the Euler equations. Elgindi (2021) proved finite-time blowup for C^{1,α} solutions of the three-dimensional Euler equations. Ball's list of open problems in elasticity (2002) still guides the field. Deng, Hani and Ma (preprints, 2025) derived the Boltzmann equation for long times and from it the equations of fluids, a step toward Hilbert's sixth problem.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/Calculus/DifferentialForm`, `Mathlib/Analysis/InnerProductSpace/Laplacian.lean`, `Mathlib/Analysis/Distribution/Sobolev.lean`; little support for continuum mechanics.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
