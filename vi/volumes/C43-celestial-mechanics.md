# C43 Celestial Mechanics

Trang này bằng tiếng Anh: [English](../../volumes/C43-celestial-mechanics.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C43

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [C20 Mathematics of the Earth and the Sky](../volumes/C20-mathematics-of-the-earth-and-the-sky.md), [G16 Hình học symplectic](../volumes/G16-symplectic-geometry.md).

## Vì sao nên đọc

The n-body problem is the oldest problem of dynamics and still has open questions about stability, collisions and chaos. This volume treats central configurations, periodic orbits, KAM theory for planets, instability and Arnold diffusion, and the dynamics of star systems.

**Cột mốc.** Arnold's theorem on the stability of planetary systems: for small masses, the planetary problem has a set of quasi-periodic motions of positive measure (completed by Féjoz 2004 and Chierchia and Pinzari 2011).

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Introduction to Hamiltonian Dynamical Systems and the N-Body Problem](https://doi.org/10.1007/978-0-387-09724-4) - Kenneth R. Meyer, Glen R. Hall và cs., 2009, sách, Springer. A graduate text on Hamiltonian systems and the n-body problem, with the integrals, central configurations, the restricted three-body problem, normal forms and stability of orbits.
- [Mathematical Aspects of Classical and Celestial Mechanics](https://doi.org/10.1007/978-3-540-48926-9) - Vladimir I. Arnold, Valery V. Kozlov và cs., 2006, sách, Springer. A survey of classical and celestial mechanics, with the n-body problem, integrability, perturbation theory, KAM theory, Arnold diffusion and averaging.
- [Lectures on Celestial Mechanics](https://doi.org/10.1007/978-3-642-87284-6) - Carl Ludwig Siegel và Jürgen K. Moser, 1971, sách, Springer. A text on the three-body problem, with collisions and regularization, periodic solutions, and the stability of motion by small-divisor methods.

## Các chương trong kế hoạch

1 The n-body problem, its integrals and reduction; 2 The Kepler problem and regularization; 3 Central configurations and Smale's sixth problem; 4 Collisions and Sundman's theorem; 5 The restricted three-body problem; 6 Periodic orbits by variational methods: the figure eight; 7 KAM theory and planetary stability; 8 Nekhoroshev estimates; 9 Arnold diffusion; 10 Oscillatory motions and Chazy's classification; 11 Stellar dynamics and the Vlasov-Poisson system; 12 The long-term stability of the solar system.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Lectures on Celestial Mechanics](https://doi.org/10.1007/978-3-642-87284-6) - Carl Ludwig Siegel và Jürgen K. Moser, 1971, sách, Springer. A text on the three-body problem, with collisions and regularization, periodic solutions, and the stability of motion by small-divisor methods.
- [Mathematical Aspects of Classical and Celestial Mechanics](https://doi.org/10.1007/978-3-540-48926-9) - Vladimir I. Arnold, Valery V. Kozlov và cs., 2006, sách, Springer. A survey of classical and celestial mechanics, with the n-body problem, integrability, perturbation theory, KAM theory, Arnold diffusion and averaging.
- [Introduction to Hamiltonian Dynamical Systems and the N-Body Problem](https://doi.org/10.1007/978-0-387-09724-4) - Kenneth R. Meyer, Glen R. Hall và cs., 2009, sách, Springer. A graduate text on Hamiltonian systems and the n-body problem, with the integrals, central configurations, the restricted three-body problem, normal forms and stability of orbits.

## Nguồn trong kế hoạch

Arnold, Kozlov and Neishtadt, *Mathematical Aspects of Classical and Celestial Mechanics* (3rd edition, 2006); Siegel and Moser, *Lectures on Celestial Mechanics* (1971); Meyer, Hall and Offin, *Introduction to Hamiltonian Dynamical Systems and the N-Body Problem* (2nd edition, 2009).

### Nghiên cứu gần đây trong kế hoạch

Hampton and Moeckel (2006) proved that four bodies have finitely many central configurations, and Albouy and Kaloshin (2012) proved it for five bodies in the plane with generic masses. Chenciner and Montgomery (2000) found the figure-eight orbit. Féjoz (2004) and Chierchia and Pinzari (2011) completed Arnold's planetary theorem. Bernard, Kaloshin and Zhang (2016) and Kaloshin and Zhang (2020) proved Arnold diffusion for generic perturbations of a priori unstable and convex systems. Guardia, Martín and Seara (2016) proved oscillatory motions in the restricted three-body problem for all mass ratios. Laskar and Gastineau (2009) computed that Mercury has a chance of about 1 percent of collision within 5 billion years. Lemou, Méhats and Raphaël (2012) proved orbital stability of galactic models.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Geometry/Manifold`, `Mathlib/LinearAlgebra/SymplecticGroup.lean`; little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
