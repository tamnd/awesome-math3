# G29 Singularities

Trang này bằng tiếng Anh: [English](../../volumes/G29-singularities.md).

[Awesome Math 3.0](../README.md) / [Hình học và tôpô](../shelves/G-geometry-and-topology.md) / G29

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [G7 Đa tạp đại số](../volumes/G7-algebraic-varieties.md), [G9 Tôpô vi phân](../volumes/G9-differential-topology.md), [N15 Several Complex Variables](../volumes/N15-several-complex-variables.md).

## Vì sao nên đọc

What does a smooth map or a variety look like at its worst points? This volume teaches you to classify singular points up to a change of coordinates and to read their topology from the Milnor fibration. You will see the same list, A, D and E, appear in analysis, geometry and Lie theory.

**Cột mốc.** Arnold's classification of the simple singularities of functions: up to a change of coordinates, they are A_k, D_k, E_6, E_7 and E_8.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Singular Points of Plane Curves](https://doi.org/10.1017/CBO9780511617560) - C. T. C. Wall, 2004, sách, Cambridge University Press. Treats plane curve singularities with Puiseux series, resolution by blow-ups, the topology of the link as an iterated torus knot and invariants such as the Milnor number, the matter of chapter 10.
- [Singularities of Differentiable Maps, Volume I](https://doi.org/10.1007/978-1-4612-5154-5) - V. I. Arnold, S. M. Gusein-Zade và cs., 1985, sách, Birkhäuser Boston. Classifies critical points of functions with normal forms and finite determinacy and proves the A, D, E list of simple singularities, the milestone of G29, with caustics and wave fronts.
- [Singular Points of Complex Hypersurfaces](https://doi.org/10.1515/9781400881819) - John Milnor, 1968, sách, Princeton University Press. Proves the fibration theorem for an isolated hypersurface singularity, defines the Milnor number and shows that the link is a homotopy sphere in the Brieskorn examples, the matter of chapters 7, 8 and 11.

## Các chương trong kế hoạch

1 The Morse lemma; 2 Germs and the Malgrange preparation theorem; 3 Finite determinacy; 4 Stable maps (Mather); 5 Thom's elementary catastrophes; 6 Versal deformations; 7 The Milnor number; 8 The Milnor fibration; 9 Picard-Lefschetz theory and vanishing cycles; 10 Plane curve singularities: Puiseux series and the links of torus knots; 11 Brieskorn spheres; 12 Resolution of singularities in characteristic zero (Hironaka), in outline; 13 The simple singularities: A, D and E, Du Val surfaces and the McKay correspondence.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Singular Points of Complex Hypersurfaces](https://doi.org/10.1515/9781400881819) - John Milnor, 1968, sách, Princeton University Press. Proves the fibration theorem for an isolated hypersurface singularity, defines the Milnor number and shows that the link is a homotopy sphere in the Brieskorn examples, the matter of chapters 7, 8 and 11.
- [Singularities of Differentiable Maps, Volume I](https://doi.org/10.1007/978-1-4612-5154-5) - V. I. Arnold, S. M. Gusein-Zade và cs., 1985, sách, Birkhäuser Boston. Classifies critical points of functions with normal forms and finite determinacy and proves the A, D, E list of simple singularities, the milestone of G29, with caustics and wave fronts.
- [Singular Points of Plane Curves](https://doi.org/10.1017/CBO9780511617560) - C. T. C. Wall, 2004, sách, Cambridge University Press. Treats plane curve singularities with Puiseux series, resolution by blow-ups, the topology of the link as an iterated torus knot and invariants such as the Milnor number, the matter of chapter 10.

## Nguồn trong kế hoạch

Arnold, Gusein-Zade and Varchenko, Singularities of Differentiable Maps I (1985); Milnor, Singular Points of Complex Hypersurfaces (1968); Golubitsky and Guillemin, Stable Mappings and Their Singularities (1973); Wall, Singular Points of Plane Curves (2004); Kollár, Lectures on Resolution of Singularities (2007).

### Nghiên cứu gần đây trong kế hoạch

Resolution of singularities by weighted blow-ups (Abramovich, Temkin and Włodarczyk). Resolution of threefolds in positive characteristic (Cossart and Piltant). Reeb orbits and the minimal discrepancy of an isolated singularity (McLean, 2016), a link from symplectic topology to the minimal model program. Open: resolution of singularities in positive characteristic in dimension 4 and above. Zariski asked whether the multiplicity of a hypersurface singularity is a topological invariant. As of December 2026 no refereed answer is known; a preprint of OpenAI of September 2026 claims a counterexample.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/Calculus/Taylor.lean`, `Mathlib/Analysis/Calculus/Implicit.lean`. Little support: there is no Morse lemma.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
