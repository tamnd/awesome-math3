# N17 Calculus of Variations

Trang này bằng tiếng Anh: [English](../../volumes/N17-calculus-of-variations.md).

[Awesome Math 3.0](../README.md) / [Giải tích](../shelves/N-analysis.md) / N17

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [N11 Phương trình eliptic](../volumes/N11-elliptic-equations.md), [C8 Cơ học cổ điển](../volumes/C8-classical-mechanics.md).

Đọc tiếp: [N21 Optimal Transport](../volumes/N21-optimal-transport.md), [N32 Nonlinear Elliptic and Parabolic Regularity](../volumes/N32-nonlinear-elliptic-parabolic-regularity.md), [N34 Minimal Surfaces and Min-Max Theory](../volumes/N34-minimal-surfaces-min-max.md), [C41 Mathematics of Materials](../volumes/C41-mathematics-of-materials.md).

## Vì sao nên đọc

Many laws of nature say that a quantity is as small as it can be: light takes the fastest path, a soap film has least area, an elastic body has least energy. This volume finds minimizers by compactness and convexity, proves that they are regular, and extends the method to optimal control and to the Hamilton-Jacobi equation.

**Cột mốc.** The solution of Hilbert's 19th problem: minimizers of regular convex integrals are smooth (De Giorgi and Nash).

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Direct Methods in the Calculus of Variations](https://doi.org/10.1007/978-0-387-55249-1) - Bernard Dacorogna, 2008, sách, Springer. Proves existence of minimizers by lower semicontinuity and compactness, and treats the vectorial case with convexity, polyconvexity, quasiconvexity and rank one convexity, and relaxation.
- [Variational Methods: Applications to Nonlinear Partial Differential Equations and Hamiltonian Systems](https://doi.org/10.1007/978-3-540-74013-1) - Michael Struwe, 2008, sách, Springer. Treats the direct method, minimax methods with the mountain pass lemma and Palais-Smale condition, and the loss of compactness at the critical Sobolev exponent.
- [Direct Methods in the Calculus of Variations](https://doi.org/10.1142/5002) - Enrico Giusti, 2003, sách, World Scientific. Gives the regularity of minimizers of integral functionals, with De Giorgi classes, Hölder continuity of minima, partial regularity for systems and higher integrability.
- [Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations](https://doi.org/10.1007/978-0-8176-4755-1) - Martino Bardi và Italo Capuzzo-Dolcetta, 1997, sách, Birkhäuser. Introduces viscosity solutions of first-order Hamilton-Jacobi equations and shows that the value function of an optimal control problem solves the Bellman equation.

## Các chương trong kế hoạch

1 Classical problems and the Euler-Lagrange equation; 2 The second variation, Jacobi fields and conjugate points; 3 Symmetries and Noether's theorem; 4 The direct method; 5 Convexity, lower semicontinuity and Tonelli's theorem; 6 Regularity of minimizers and Hilbert's 19th problem; 7 Quasiconvexity, polyconvexity and nonlinear elasticity; 8 Relaxation and Young measures; 9 Gamma-convergence; 10 Critical points and the mountain pass theorem; 11 Optimal control and Pontryagin's maximum principle; 12 Hamilton-Jacobi equations and viscosity solutions.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations](https://doi.org/10.1007/978-0-8176-4755-1) - Martino Bardi và Italo Capuzzo-Dolcetta, 1997, sách, Birkhäuser. Introduces viscosity solutions of first-order Hamilton-Jacobi equations and shows that the value function of an optimal control problem solves the Bellman equation.
- [Direct Methods in the Calculus of Variations](https://doi.org/10.1142/5002) - Enrico Giusti, 2003, sách, World Scientific. Gives the regularity of minimizers of integral functionals, with De Giorgi classes, Hölder continuity of minima, partial regularity for systems and higher integrability.
- [Direct Methods in the Calculus of Variations](https://doi.org/10.1007/978-0-387-55249-1) - Bernard Dacorogna, 2008, sách, Springer. Proves existence of minimizers by lower semicontinuity and compactness, and treats the vectorial case with convexity, polyconvexity, quasiconvexity and rank one convexity, and relaxation.
- [Variational Methods: Applications to Nonlinear Partial Differential Equations and Hamiltonian Systems](https://doi.org/10.1007/978-3-540-74013-1) - Michael Struwe, 2008, sách, Springer. Treats the direct method, minimax methods with the mountain pass lemma and Palais-Smale condition, and the loss of compactness at the critical Sobolev exponent.

## Nguồn trong kế hoạch

Dacorogna, *Direct Methods in the Calculus of Variations* (2nd edition, 2008); Giusti, *Direct Methods in the Calculus of Variations* (2003); Struwe, *Variational Methods* (4th edition, 2008); Bardi and Capuzzo-Dolcetta, *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations* (1997).

### Nghiên cứu gần đây trong kế hoạch

Figalli, Maggi and Pratelli (Inventiones, 2010) proved a sharp quantitative form of the Wulff isoperimetric inequality. Evans and Smart (2011) proved that infinity-harmonic functions are differentiable everywhere. Cabré, Figalli, Ros-Oton and Serra (Acta Mathematica, 2020) proved that stable solutions of semilinear elliptic equations are smooth up to dimension 9.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/Calculus/LagrangeMultipliers.lean`, `Mathlib/Analysis/Convex`; little support for the Euler-Lagrange equation and the direct method.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
