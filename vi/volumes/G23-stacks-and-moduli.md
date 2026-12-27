# G23 Stacks and Moduli

Trang này bằng tiếng Anh: [English](../../volumes/G23-stacks-and-moduli.md).

[Awesome Math 3.0](../README.md) / [Hình học và tôpô](../shelves/G-geometry-and-topology.md) / G23

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [G14 Cohomology of Schemes](../volumes/G14-cohomology-of-schemes.md), [A11 Algebraic Groups](../volumes/A11-algebraic-groups.md).

Đọc tiếp: [G38 Enumerative Geometry](../volumes/G38-enumerative-geometry.md), [X2 Derived Algebraic Geometry](../volumes/X2-derived-algebraic-geometry.md), [X5 Mirror Symmetry](../volumes/X5-mirror-symmetry.md).

## Vì sao nên đọc

To classify curves of genus g you want a space whose points are the curves. Because curves have automorphisms, such a space exists only as a stack. This volume builds the tools, Hilbert schemes, invariant theory and stacks, and constructs the moduli of stable curves.

**Cột mốc.** The theorem of Deligne and Mumford: the moduli of stable curves of genus g ≥ 2 is a smooth proper Deligne-Mumford stack over the integers, with irreducible fibres and a projective coarse space.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Algebraic Spaces and Stacks](https://doi.org/10.1090/coll/062) - Martin Olsson, 2016, sách, American Mathematical Society. A graduate text that builds Grothendieck topologies, descent, algebraic spaces and algebraic stacks and applies them to moduli of curves, the material of chapters 4 to 6.
- [Geometry of Algebraic Curves, Volume II](https://doi.org/10.1007/978-3-540-69392-5) - Enrico Arbarello, Maurizio Cornalba và cs., 2011, sách, Springer Berlin Heidelberg. Builds the moduli of stable curves with nodal curves, deformation theory and the Deligne-Mumford compactification, and develops tautological classes on it, the matter of chapters 6 and 9.
- [Moduli of Curves](https://doi.org/10.1007/b98867) - Joe Harris và Ian Morrison, 1998, sách, Springer-Verlag. Introduces the moduli of stable curves with Hilbert schemes, GIT and the stable reduction theorem and computes with its divisor classes, through many examples.
- [Geometric Invariant Theory](https://doi.org/10.1007/978-3-642-57916-5) - David Mumford, John Fogarty và cs., 1994, sách, Springer Berlin Heidelberg. A book on quotients by reductive groups, stability and the Hilbert-Mumford criterion, with the GIT construction of moduli of curves and of abelian varieties, the subject of chapter 3.

## Các chương trong kế hoạch

1 Moduli problems and representable functors; 2 Hilbert and Quot schemes; 3 Geometric invariant theory; 4 Groupoids and stacks; 5 Algebraic stacks; 6 The moduli of curves and the Deligne-Mumford compactification; 7 Moduli of vector bundles on a curve; 8 The stack Bun_G of G-bundles on a curve; 9 Intersection theory on the moduli of curves: tautological classes; 10 Good moduli spaces and the existence theorem of Alper, Halpern-Leistner and Heinloth; 11 Moduli of stable pairs in higher dimension.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Geometric Invariant Theory](https://doi.org/10.1007/978-3-642-57916-5) - David Mumford, John Fogarty và cs., 1994, sách, Springer Berlin Heidelberg. A book on quotients by reductive groups, stability and the Hilbert-Mumford criterion, with the GIT construction of moduli of curves and of abelian varieties, the subject of chapter 3.
- [Moduli of Curves](https://doi.org/10.1007/b98867) - Joe Harris và Ian Morrison, 1998, sách, Springer-Verlag. Introduces the moduli of stable curves with Hilbert schemes, GIT and the stable reduction theorem and computes with its divisor classes, through many examples.
- [Geometry of Algebraic Curves, Volume II](https://doi.org/10.1007/978-3-540-69392-5) - Enrico Arbarello, Maurizio Cornalba và cs., 2011, sách, Springer Berlin Heidelberg. Builds the moduli of stable curves with nodal curves, deformation theory and the Deligne-Mumford compactification, and develops tautological classes on it, the matter of chapters 6 and 9.
- [Algebraic Spaces and Stacks](https://doi.org/10.1090/coll/062) - Martin Olsson, 2016, sách, American Mathematical Society. A graduate text that builds Grothendieck topologies, descent, algebraic spaces and algebraic stacks and applies them to moduli of curves, the material of chapters 4 to 6.

## Nguồn trong kế hoạch

Olsson, Algebraic Spaces and Stacks (2016); Harris and Morrison, Moduli of Curves (1998); Mumford, Fogarty and Kirwan, Geometric Invariant Theory (1994); Arbarello, Cornalba and Griffiths, Geometry of Algebraic Curves II (2011).

### Nghiên cứu gần đây trong kế hoạch

Good moduli spaces (Alper, 2013) and a criterion for their existence (Alper, Halpern-Leistner and Heinloth, 2023). The Luna étale slice theorem for algebraic stacks (Alper, Hall and Rydh, 2020). Θ-stratifications and the structure of instability (Halpern-Leistner). The moduli of stable varieties and pairs (Kollár, 2023). The top weight cohomology of M_g grows at least exponentially (Chan, Galatius and Payne, 2021). The Stacks Project as an open reference.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/CategoryTheory/Sites`, `Mathlib/AlgebraicGeometry/Sites/Representability.lean`. Little support for stacks.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
