# C10 Numerical PDE

Trang này bằng tiếng Anh: [English](../../volumes/C10-numerical-pde.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C10

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [N11 Phương trình eliptic](../volumes/N11-elliptic-equations.md), [C3 Đại số tuyến tính số](../volumes/C3-numerical-linear-algebra.md).

Đọc tiếp: [C25 Finite Element Exterior Calculus](../volumes/C25-finite-element-exterior-calculus.md), [C27 Uncertainty Quantification](../volumes/C27-uncertainty-quantification.md), [C28 Scientific Machine Learning](../volumes/C28-scientific-machine-learning.md).

## Vì sao nên đọc

Engineers and scientists solve PDEs on computers every day with finite differences, finite elements and spectral methods. This volume proves when these methods converge, at what rate, and how to estimate the error from the computed solution.

**Cột mốc.** Quasi-optimality of Galerkin methods under the inf-sup condition, with the convergence rate h^k for finite elements of degree k.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Finite Elements I: Approximation and Interpolation](https://doi.org/10.1007/978-3-030-56341-7) - Alexandre Ern và Jean-Luc Guermond, 2021, sách, Springer. The first of three volumes on finite elements, which builds simplicial and other finite element spaces and proves interpolation, quasi-interpolation and best approximation estimates.
- [Finite Elements II: Galerkin Approximation, Elliptic and Mixed PDEs](https://doi.org/10.1007/978-3-030-56923-5) - Alexandre Ern và Jean-Luc Guermond, 2021, sách, Springer. The second volume, on Galerkin approximation of elliptic problems, with the inf-sup theory, mixed finite elements, discontinuous Galerkin methods and a posteriori estimates.
- [Finite Elements III: First-Order and Time-Dependent PDEs](https://doi.org/10.1007/978-3-030-57348-5) - Alexandre Ern và Jean-Luc Guermond, 2021, sách, Springer. The third volume, on first-order and time-dependent problems, with time stepping for parabolic equations and finite elements for hyperbolic equations and conservation laws.
- [Mixed Finite Element Methods and Applications](https://doi.org/10.1007/978-3-642-36519-5) - Daniele Boffi, Franco Brezzi và cs., 2013, sách, Springer. A book on saddle point problems, which proves the Babuška-Brezzi theory and applies mixed elements to Darcy flow, Stokes flow, elasticity and Maxwell's equations.
- [The Mathematical Theory of Finite Element Methods](https://doi.org/10.1007/978-0-387-75934-0) - Susanne C. Brenner và L. Ridgway Scott, 2008, sách, Springer. A graduate text on finite elements, from Sobolev spaces and interpolation to Céa's lemma, multigrid and mixed methods, with full proofs of the a priori error estimates.

## Các chương trong kế hoạch

1 Finite differences for the Poisson equation; 2 Consistency, stability and the Lax equivalence theorem; 3 Weak formulations and the Galerkin method; 4 Finite element spaces and interpolation; 5 Céa's lemma and a priori estimates; 6 Solving the discrete system: conjugate gradients and multigrid; 7 Time stepping for parabolic problems; 8 Conservation laws and finite volumes; 9 Spectral methods; 10 Discontinuous Galerkin methods; 11 A posteriori estimates and adaptivity; 12 Saddle point problems: the Babuška-Brezzi theory and mixed methods.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [The Mathematical Theory of Finite Element Methods](https://doi.org/10.1007/978-0-387-75934-0) - Susanne C. Brenner và L. Ridgway Scott, 2008, sách, Springer. A graduate text on finite elements, from Sobolev spaces and interpolation to Céa's lemma, multigrid and mixed methods, with full proofs of the a priori error estimates.
- [Mixed Finite Element Methods and Applications](https://doi.org/10.1007/978-3-642-36519-5) - Daniele Boffi, Franco Brezzi và cs., 2013, sách, Springer. A book on saddle point problems, which proves the Babuška-Brezzi theory and applies mixed elements to Darcy flow, Stokes flow, elasticity and Maxwell's equations.
- [Finite Elements I: Approximation and Interpolation](https://doi.org/10.1007/978-3-030-56341-7) - Alexandre Ern và Jean-Luc Guermond, 2021, sách, Springer. The first of three volumes on finite elements, which builds simplicial and other finite element spaces and proves interpolation, quasi-interpolation and best approximation estimates.
- [Finite Elements II: Galerkin Approximation, Elliptic and Mixed PDEs](https://doi.org/10.1007/978-3-030-56923-5) - Alexandre Ern và Jean-Luc Guermond, 2021, sách, Springer. The second volume, on Galerkin approximation of elliptic problems, with the inf-sup theory, mixed finite elements, discontinuous Galerkin methods and a posteriori estimates.
- [Finite Elements III: First-Order and Time-Dependent PDEs](https://doi.org/10.1007/978-3-030-57348-5) - Alexandre Ern và Jean-Luc Guermond, 2021, sách, Springer. The third volume, on first-order and time-dependent problems, with time stepping for parabolic equations and finite elements for hyperbolic equations and conservation laws.
- [Finite element exterior calculus, homological techniques, and applications](https://doi.org/10.1017/S0962492906210018) - Douglas N. Arnold, Richard S. Falk và cs., 2006, bài báo, Acta Numerica. The survey that founded finite element exterior calculus, which uses differential forms and bounded cochain projections to explain why some mixed finite elements are stable.

## Nguồn trong kế hoạch

Brenner and Scott, *The Mathematical Theory of Finite Element Methods* (3rd edition, 2008); Ern and Guermond, *Finite Elements I to III* (2021); LeVeque, *Finite Volume Methods for Hyperbolic Problems* (2002); Boffi, Brezzi and Fortin, *Mixed Finite Element Methods and Applications* (2013).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Alexandre Ern** - Các tập: [C10](../volumes/C10-numerical-pde.md). Số công trình được trích dẫn: 3.
- **Jean-Luc Guermond** - Các tập: [C10](../volumes/C10-numerical-pde.md). Số công trình được trích dẫn: 3.

### Nghiên cứu gần đây trong kế hoạch

Arnold, Falk and Winther (2006, 2010) built finite element exterior calculus. Beirão da Veiga, Brezzi, Cangiani, Manzini, Marini and Russo (2013) introduced the virtual element method, and Di Pietro, Ern and Lemaire (2014) the hybrid high-order method. Carstensen, Feischl, Page and Praetorius (2014) gave axioms for optimal adaptive methods. Hughes, Cottrell and Bazilevs (2005) started isogeometric analysis, and Cockburn, Gopalakrishnan and Lazarov (2009) the hybridizable discontinuous Galerkin method.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/InnerProductSpace/LaxMilgram.lean`, `Mathlib/Analysis/Distribution/Sobolev.lean`, `Mathlib/Analysis/FunctionalSpaces/SobolevInequality.lean`; no discretizations.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
