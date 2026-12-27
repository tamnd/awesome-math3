# G15 Complex Geometry

Trang này bằng tiếng Anh: [English](../../volumes/G15-complex-geometry.md).

[Awesome Math 3.0](../README.md) / [Hình học và tôpô](../shelves/G-geometry-and-topology.md) / G15

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [G6 Mặt Riemann](../volumes/G6-riemann-surfaces.md), [G11 Characteristic Classes](../volumes/G11-characteristic-classes.md), [N11 Phương trình eliptic](../volumes/N11-elliptic-equations.md).

Đọc tiếp: [N50 Pluripotential Theory and Complex Monge-Ampère Equations](../volumes/N50-pluripotential-theory-complex-monge-ampere.md), [G22 Birational Geometry](../volumes/G22-birational-geometry.md), [G37 Hodge Theory](../volumes/G37-hodge-theory.md), [X5 Mirror Symmetry](../volumes/X5-mirror-symmetry.md), [X11 Combinatorial Hodge Theory](../volumes/X11-combinatorial-hodge-theory.md).

## Vì sao nên đọc

On a compact Kähler manifold, analysis, topology and algebra meet: harmonic forms compute the cohomology, and the cohomology splits by type. This volume proves the Hodge decomposition and the Kodaira theorems, the tools that tell you when a complex manifold is projective.

**Cột mốc.** The Kodaira embedding theorem: a compact complex manifold with a positive line bundle embeds in projective space.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Complex Geometry: An Introduction](https://doi.org/10.1007/b137952) - Daniel Huybrechts, 2005, sách, Springer-Verlag. A graduate text that goes from complex manifolds and holomorphic bundles through Kähler identities, Hodge decomposition, Lefschetz theorems and Kodaira vanishing and embedding, the order of G15.
- [Hodge Theory and Complex Algebraic Geometry I](https://doi.org/10.1017/CBO9780511615344) - Claire Voisin, 2002, sách, Cambridge University Press. Proves the Hodge decomposition and the Lefschetz theorems on compact Kähler manifolds and introduces variations of Hodge structure, the base for chapters 4 to 6 and 11 of G15 and for G37.
- [Differential Analysis on Complex Manifolds](https://doi.org/10.1007/978-1-4757-3946-6) - R. O. Wells, 1980, sách, Springer New York. Develops elliptic operators, harmonic theory and the Hodge theorem on compact complex manifolds and ends with the Kodaira embedding theorem, the analytic side of G15.

## Các chương trong kế hoạch

1 Complex manifolds; 2 Holomorphic vector bundles; 3 Hermitian and Kähler metrics; 4 The Hodge theorem; 5 The Hodge decomposition; 6 The Lefschetz theorems; 7 Kodaira vanishing; 8 Kodaira embedding; 9 Hermitian bundles, curvature and Chern classes; 10 Yau's solution of the Calabi conjecture (1978), statement and structure; 11 Variations of Hodge structure.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Differential Analysis on Complex Manifolds](https://doi.org/10.1007/978-1-4757-3946-6) - R. O. Wells, 1980, sách, Springer New York. Develops elliptic operators, harmonic theory and the Hodge theorem on compact complex manifolds and ends with the Kodaira embedding theorem, the analytic side of G15.
- [Hodge Theory and Complex Algebraic Geometry I](https://doi.org/10.1017/CBO9780511615344) - Claire Voisin, 2002, sách, Cambridge University Press. Proves the Hodge decomposition and the Lefschetz theorems on compact Kähler manifolds and introduces variations of Hodge structure, the base for chapters 4 to 6 and 11 of G15 and for G37.
- [Complex Geometry: An Introduction](https://doi.org/10.1007/b137952) - Daniel Huybrechts, 2005, sách, Springer-Verlag. A graduate text that goes from complex manifolds and holomorphic bundles through Kähler identities, Hodge decomposition, Lefschetz theorems and Kodaira vanishing and embedding, the order of G15.

## Nguồn trong kế hoạch

Griffiths and Harris, Principles of Algebraic Geometry (1978); Huybrechts, Complex Geometry (2005); Voisin, Hodge Theory and Complex Algebraic Geometry I (2002); Wells, Differential Analysis on Complex Manifolds (1980).

### Nghiên cứu gần đây trong kế hoạch

Kähler-Einstein metrics on Fano manifolds exist exactly when the manifold is K-polystable (Chen, Donaldson and Sun, 2015), the subject of G40. Compact Kähler manifolds that are not homotopy equivalent to any projective manifold (Voisin, 2004), which settle Kodaira's problem. Open: the Hodge conjecture, the subject of G37.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Geometry/Manifold/Complex.lean`. Little support: `Mathlib/RingTheory/Kaehler` is about Kähler differentials, not Kähler metrics.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
