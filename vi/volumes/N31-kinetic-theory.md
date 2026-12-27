# N31 Kinetic Theory

Trang này bằng tiếng Anh: [English](../../volumes/N31-kinetic-theory.md).

[Awesome Math 3.0](../README.md) / [Giải tích](../shelves/N-analysis.md) / N31

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [N22 Evolution Equations](../volumes/N22-evolution-equations.md), [P3 Lý thuyết xác suất](../volumes/P3-probability-theory.md).

## Vì sao nên đọc

Between particles and fluids lies the kinetic description: a density on positions and velocities that obeys the Boltzmann, Landau or Vlasov equation. Kinetic theory asks how the irreversible laws of fluids come from reversible mechanics, which is Hilbert's sixth problem, and it gives tools such as hypocoercivity and Landau damping.

**Cột mốc.** Lanford's theorem: for a short time, the empirical measure of a hard-sphere gas in the Boltzmann-Grad limit tends to a solution of the Boltzmann equation, in the form given by Gallagher, Saint-Raymond and Texier (2013).

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [From Newton to Boltzmann: Hard Spheres and Short-range Potentials](https://arxiv.org/abs/1208.5753) - Isabelle Gallagher, Laure Saint-Raymond và cs., 2013, sách (miễn phí), European Mathematical Society. [doi](https://doi.org/10.4171/129). Gives a full proof of the theorem of Lanford, which derives the Boltzmann equation for short times from a system of hard spheres or short-range particles.
- [Hydrodynamic Limits of the Boltzmann Equation](https://doi.org/10.1007/978-3-540-92847-8) - Laure Saint-Raymond, 2009, sách, Springer. Derives the equations of fluid mechanics from the Boltzmann equation, with the formal limits, the tools of the proofs, and the incompressible Navier-Stokes and Euler limits.
- [The Cauchy Problem in Kinetic Theory](https://doi.org/10.1137/1.9781611971477) - Robert T. Glassey, 1996, sách, Society for Industrial and Applied Mathematics. Proves existence theorems for the Boltzmann, Vlasov-Poisson and Vlasov-Maxwell equations, with the DiPerna-Lions renormalized solutions.

## Các chương trong kế hoạch

1 Particles, kinetic and fluid descriptions; 2 The Vlasov-Poisson equation; 3 Landau damping; 4 The Boltzmann equation, its collision operator and the H-theorem; 5 Cauchy theory near equilibrium; 6 Renormalized solutions of DiPerna and Lions; 7 Hypocoercivity and convergence to equilibrium; 8 Averaging lemmas; 9 The Landau equation; 10 Hydrodynamic limits; 11 Derivation from particles: Lanford's theorem; 12 Wave turbulence and the wave kinetic equation; 13 Hilbert's sixth problem.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [From Newton to Boltzmann: Hard Spheres and Short-range Potentials](https://arxiv.org/abs/1208.5753) - Isabelle Gallagher, Laure Saint-Raymond và cs., 2013, sách (miễn phí), European Mathematical Society. [doi](https://doi.org/10.4171/129). Gives a full proof of the theorem of Lanford, which derives the Boltzmann equation for short times from a system of hard spheres or short-range particles.
- [The Cauchy Problem in Kinetic Theory](https://doi.org/10.1137/1.9781611971477) - Robert T. Glassey, 1996, sách, Society for Industrial and Applied Mathematics. Proves existence theorems for the Boltzmann, Vlasov-Poisson and Vlasov-Maxwell equations, with the DiPerna-Lions renormalized solutions.
- [Hydrodynamic Limits of the Boltzmann Equation](https://doi.org/10.1007/978-3-540-92847-8) - Laure Saint-Raymond, 2009, sách, Springer. Derives the equations of fluid mechanics from the Boltzmann equation, with the formal limits, the tools of the proofs, and the incompressible Navier-Stokes and Euler limits.
- [A review of mathematical topics in collisional kinetic theory](https://doi.org/10.1016/S1874-5792(02)80004-0) - Cédric Villani, 2002, chương sách, Handbook of Mathematical Fluid Dynamics, Volume 1. A long survey of the Boltzmann and Landau equations, with the Cauchy problem, entropy and entropy production, regularity, and convergence to equilibrium.

## Nguồn trong kế hoạch

Villani, "A review of mathematical topics in collisional kinetic theory" (Handbook of Mathematical Fluid Dynamics, 2002); Saint-Raymond, *Hydrodynamic Limits of the Boltzmann Equation* (2009); Gallagher, Saint-Raymond and Texier, *From Newton to Boltzmann* (2013); Glassey, *The Cauchy Problem in Kinetic Theory* (1996).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Laure Saint-Raymond** - Các tập: [N31](../volumes/N31-kinetic-theory.md). Số công trình được trích dẫn: 2.

### Nghiên cứu gần đây trong kế hoạch

Villani (2009): hypocoercivity. Mouhot and Villani (Acta Mathematica, 2011): nonlinear Landau damping. Gallagher, Saint-Raymond and Texier (2013): Lanford's theorem with full proofs. Dolbeault, Mouhot and Schmeiser (2015): hypocoercivity for linear kinetic equations with conservation laws. Imbert and Silvestre: conditional regularity for the non-cutoff Boltzmann equation. Deng and Hani (Inventiones, 2023): rigorous derivation of the wave kinetic equation. Guillen and Silvestre (2023): the Landau equation with Coulomb potential does not blow up. Deng, Hani and Ma (preprints, 2024 and 2025): long-time derivation of the Boltzmann equation and of the fluid equations from particles, towards Hilbert's sixth problem.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
