# X14 Arithmetic Quantum Chaos

Trang này bằng tiếng Anh: [English](../../volumes/X14-arithmetic-quantum-chaos.md).

[Awesome Math 3.0](../README.md) / [Hướng nghiên cứu mới](../shelves/X-frontiers.md) / X14

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [N48 Quantum Chaos and Scattering Resonances](../volumes/N48-quantum-chaos-scattering-resonances.md), [T11 Automorphic Forms](../volumes/T11-automorphic-forms.md), [X8 Homogeneous Dynamics](../volumes/X8-homogeneous-dynamics.md).

## Vì sao nên đọc

Quantum ergodicity (N48) says that most high-frequency eigenfunctions on a chaotic surface spread out evenly. On arithmetic surfaces the Hecke operators give extra symmetry, and with it one can prove that every eigenfunction does. The proof joins automorphic forms, the measure rigidity of homogeneous dynamics and analytic number theory, and is one of the clearest places to see three shelves work as one.

**Cột mốc.** Lindenstrauss's arithmetic quantum unique ergodicity (2006): on a compact arithmetic hyperbolic surface, Hecke-Maass eigenforms equidistribute as the eigenvalue grows; with Soundararajan's proof that no mass escapes on the modular surface (2010), which completes the case of $\mathrm{SL}_2(\mathbb{Z}) \backslash \mathbb{H}$.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Eigenfunctions of the Laplacian on a Riemannian Manifold](https://doi.org/10.1090/cbms/125) - Steve Zelditch, 2017, sách, American Mathematical Society. Surveys local and global properties of Laplace eigenfunctions, with sup norm bounds, nodal sets, quantum ergodicity and the link between the geodesic flow and the spectrum.
- [Semiclassical Analysis](https://doi.org/10.1090/gsm/138) - Maciej Zworski, 2012, sách, American Mathematical Society. A graduate text on semiclassical quantization, with the stationary phase method, the symbol calculus, Egorov's theorem, quantum ergodicity and the Weyl law for the number of eigenvalues.

## Các chương trong kế hoạch

1 From quantum ergodicity to the arithmetic question; 2 Arithmetic hyperbolic surfaces and quaternion algebras; 3 Hecke operators and Hecke-Maass forms; 4 Microlocal lifts and invariant quantum limits; 5 Positive entropy from the Hecke correspondence (Bourgain and Lindenstrauss); 6 Measure rigidity for diagonal flows; 7 Arithmetic quantum unique ergodicity (Lindenstrauss); 8 No escape of mass on the modular surface (Soundararajan); 9 Holomorphic quantum unique ergodicity (Holowinsky and Soundararajan); 10 Quantum variance and L-functions; 11 Graphs, random waves and random matrices; 12 Open problems: rates, sup norms and non-arithmetic surfaces.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Semiclassical Analysis](https://doi.org/10.1090/gsm/138) - Maciej Zworski, 2012, sách, American Mathematical Society. A graduate text on semiclassical quantization, with the stationary phase method, the symbol calculus, Egorov's theorem, quantum ergodicity and the Weyl law for the number of eigenvalues.
- [Eigenfunctions of the Laplacian on a Riemannian Manifold](https://doi.org/10.1090/cbms/125) - Steve Zelditch, 2017, sách, American Mathematical Society. Surveys local and global properties of Laplace eigenfunctions, with sup norm bounds, nodal sets, quantum ergodicity and the link between the geodesic flow and the spectrum.
- [Recent developments in mathematical quantum chaos](https://arxiv.org/abs/0911.4312) - Steve Zelditch, 2009, bài báo (miễn phí), Current Developments in Mathematics. [doi](https://doi.org/10.4310/CDM.2009.v2009.n1.a4). A survey of quantum ergodicity, quantum limits, entropy bounds and arithmetic quantum unique ergodicity, for chapters 1, 4 and 7.
- [Recent progress on the quantum unique ergodicity conjecture](https://doi.org/10.1090/S0273-0979-2011-01323-4) - Peter Sarnak, 2011, bài báo, Bulletin of the American Mathematical Society. Sarnak's survey of the proofs of arithmetic quantum unique ergodicity by Lindenstrauss and Soundararajan and of holomorphic quantum unique ergodicity by Holowinsky and Soundararajan, for chapters 7 to 9.

## Nguồn trong kế hoạch

Zworski, Semiclassical Analysis (2012); Zelditch, Eigenfunctions of the Laplacian on a Riemannian Manifold (CBMS, 2017); Sarnak, Recent progress on the quantum unique ergodicity conjecture, Bull. AMS (2011).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Steve Zelditch** - Các tập: [N48](../volumes/N48-quantum-chaos-scattering-resonances.md), [X14](../volumes/X14-arithmetic-quantum-chaos.md). Số công trình được trích dẫn: 2.

### Nghiên cứu gần đây trong kế hoạch

Arithmetic quantum unique ergodicity for compact arithmetic surfaces (Lindenstrauss, 2006) and no escape of mass on the modular surface (Soundararajan, 2010); quantum unique ergodicity for holomorphic Hecke eigenforms (Holowinsky and Soundararajan, 2010); quantum variance and its link to central values of L-functions; bounds for sup norms of Hecke-Maass forms; quantum unique ergodicity on large regular graphs and for joint quasimodes (Brooks and Lindenstrauss, 2014); the analytic side, entropy bounds and the fractal uncertainty principle, is in N48. Open: quantum unique ergodicity for non-arithmetic surfaces, and effective rates in the arithmetic case.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, `Mathlib/Dynamics/Ergodic`, `Mathlib/NumberTheory/ModularForms`, `Mathlib/Analysis/Distribution`. Semiclassical measures and Maass forms are not in Mathlib; the milestone is stated with a written reason.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
