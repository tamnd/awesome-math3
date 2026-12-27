# N22 Evolution Equations

Trang này bằng tiếng Anh: [English](../../volumes/N22-evolution-equations.md).

[Awesome Math 3.0](../README.md) / [Giải tích](../shelves/N-analysis.md) / N22

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [N11 Phương trình eliptic](../volumes/N11-elliptic-equations.md), [N13 Giải tích điều hòa](../volumes/N13-harmonic-analysis.md).

Đọc tiếp: [N18 Nonlinear Dispersive and Wave Equations](../volumes/N18-nonlinear-dispersive-wave-equations.md), [N30 Mathematical Fluid Dynamics](../volumes/N30-mathematical-fluid-dynamics.md), [N31 Kinetic Theory](../volumes/N31-kinetic-theory.md), [C44 Geophysical Fluid Dynamics](../volumes/C44-geophysical-fluid-dynamics.md).

## Vì sao nên đọc

Equations that change in time ask different questions from elliptic ones: does a solution exist for all time, does it blow up, does it scatter? This volume gives the linear theory (semigroups, energy and dispersive estimates) and the first nonlinear results, and prepares the research volumes on waves, fluids and kinetic theory.

**Cột mốc.** Leray's theorem: the Navier-Stokes equations in ℝ^3 have a global weak solution for each initial velocity of finite energy, with the Fujita-Kato theorem on local smooth solutions.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [The Three-Dimensional Navier-Stokes Equations: Classical Theory](https://doi.org/10.1017/CBO9781139095143) - James C. Robinson, José L. Rodrigo và cs., 2016, sách, Cambridge University Press. A graduate text on weak and strong solutions of the Navier-Stokes equations, with Leray-Hopf solutions, conditions for regularity and the partial regularity theorem of Caffarelli, Kohn and Nirenberg.
- [Nonlinear Dispersive Equations](https://doi.org/10.1090/cbms/106) - Terence Tao, 2006, sách, American Mathematical Society. Treats Strichartz estimates, local and global well-posedness, conservation laws and scattering for nonlinear Schrödinger, wave and KdV equations, with many exercises.
- [Semigroups of Linear Operators and Applications to Partial Differential Equations](https://doi.org/10.1007/978-1-4612-5561-1) - A. Pazy, 1983, sách, Springer. Proves the Hille-Yosida and Lumer-Phillips theorems, treats analytic semigroups and nonautonomous evolution equations, and applies them to parabolic, wave and Schrödinger equations.

## Các chương trong kế hoạch

1 Semigroups of operators and the Hille-Yosida theorem; 2 Analytic semigroups and abstract parabolic equations; 3 Linear parabolic equations: energy estimates and regularity; 4 Linear hyperbolic systems and energy estimates; 5 Dispersive estimates for the Schrödinger and wave equations; 6 Strichartz estimates; 7 Local well-posedness by fixed point methods; 8 Nonlinear parabolic equations: reaction-diffusion and blow-up; 9 Systems of conservation laws; 10 The Navier-Stokes equations: Leray's weak solutions; 11 The Navier-Stokes equations: mild solutions and the Fujita-Kato theorem; 12 Gradient flows.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Semigroups of Linear Operators and Applications to Partial Differential Equations](https://doi.org/10.1007/978-1-4612-5561-1) - A. Pazy, 1983, sách, Springer. Proves the Hille-Yosida and Lumer-Phillips theorems, treats analytic semigroups and nonautonomous evolution equations, and applies them to parabolic, wave and Schrödinger equations.
- [Nonlinear Dispersive Equations](https://doi.org/10.1090/cbms/106) - Terence Tao, 2006, sách, American Mathematical Society. Treats Strichartz estimates, local and global well-posedness, conservation laws and scattering for nonlinear Schrödinger, wave and KdV equations, with many exercises.
- [The Three-Dimensional Navier-Stokes Equations: Classical Theory](https://doi.org/10.1017/CBO9781139095143) - James C. Robinson, José L. Rodrigo và cs., 2016, sách, Cambridge University Press. A graduate text on weak and strong solutions of the Navier-Stokes equations, with Leray-Hopf solutions, conditions for regularity and the partial regularity theorem of Caffarelli, Kohn and Nirenberg.

## Nguồn trong kế hoạch

Pazy, *Semigroups of Linear Operators and Applications to Partial Differential Equations* (1983); Evans, *Partial Differential Equations* (2nd edition, 2010), part II; Tao, *Nonlinear Dispersive Equations* (2006); Robinson, Rodrigo and Sadowski, *The Three-Dimensional Navier-Stokes Equations* (2016).

### Nghiên cứu gần đây trong kế hoạch

Kenig and Merle (Inventiones, 2006) introduced the concentration compactness and rigidity method for critical dispersive equations. Tao (Journal of the AMS, 2016) proved finite-time blow-up for an averaged form of the Navier-Stokes equations. Buckmaster and Vicol (Annals of Mathematics, 2019) proved that weak solutions of the Navier-Stokes equations with finite energy are not unique.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/Normed/Algebra/MatrixExponential.lean` (semigroups in finite dimension), `Mathlib/Analysis/ODE`; little support for semigroups and evolution PDE.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
