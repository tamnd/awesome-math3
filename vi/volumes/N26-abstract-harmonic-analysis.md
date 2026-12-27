# N26 Abstract Harmonic Analysis

Trang này bằng tiếng Anh: [English](../../volumes/N26-abstract-harmonic-analysis.md).

[Awesome Math 3.0](../README.md) / [Giải tích](../shelves/N-analysis.md) / N26

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [N14 Operator Algebras](../volumes/N14-operator-algebras.md), [G12 Nhóm Lie](../volumes/G12-lie-groups.md).

Đọc tiếp: [N51 Amenability and Property (T)](../volumes/N51-amenability-property-t.md).

## Vì sao nên đọc

Fourier series live on the circle and the Fourier transform on the line, but the same analysis exists on every locally compact group. This volume builds it: Haar measure, unitary representations, Peter-Weyl theory for compact groups, and the Plancherel formula for SL(2,ℝ). It ends with amenability and property (T), the two properties that sort groups in analysis.

**Cột mốc.** The Plancherel formula for SL(2,ℝ), with the Peter-Weyl theorem for compact groups.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Representation Theory of Semisimple Groups: An Overview Based on Examples](https://doi.org/10.1515/9781400883974) - Anthony W. Knapp, 1986, sách, Princeton University Press. Builds the representation theory of real semisimple Lie groups from the examples SU(2) and SL(2,R), with induced representations, the Plancherel formula and discrete series.

## Các chương trong kế hoạch

1 Topological groups and Haar measure; 2 Unitary representations and the group algebra L^1(G); 3 Positive-definite functions and the Gelfand-Raikov theorem; 4 Locally compact abelian groups: duality and the Plancherel theorem; 5 Compact groups and the Peter-Weyl theorem; 6 Induced representations and Mackey's theory; 7 Spherical functions and Gelfand pairs; 8 Representations of SL(2,ℝ); 9 The Plancherel formula for SL(2,ℝ); 10 Group C*-algebras and the reduced dual; 11 Amenable groups; 12 Property (T).

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Representation Theory of Semisimple Groups: An Overview Based on Examples](https://doi.org/10.1515/9781400883974) - Anthony W. Knapp, 1986, sách, Princeton University Press. Builds the representation theory of real semisimple Lie groups from the examples SU(2) and SL(2,R), with induced representations, the Plancherel formula and discrete series.
- [Noncommutative L^p-spaces without the completely bounded approximation property](https://arxiv.org/abs/1004.2327) - Vincent Lafforgue và Mikael de la Salle, 2011, bài báo (miễn phí), Duke Mathematical Journal. [doi](https://doi.org/10.1215/00127094-1443478). Uses a strong form of property (T) for lattices in SL(3,R) to find noncommutative L^p spaces without the completely bounded approximation property.

## Nguồn trong kế hoạch

Folland, *A Course in Abstract Harmonic Analysis* (2nd edition, 2016); Knapp, *Representation Theory of Semisimple Groups* (1986); Bekka, de la Harpe and Valette, *Kazhdan's Property (T)* (2008).

### Nghiên cứu gần đây trong kế hoạch

Kaluba, Nowak and Ozawa (2019) proved with a computer-checked certificate that Aut(F_5) has property (T). Lafforgue and de la Salle (2011) found noncommutative L^p spaces without the approximation property, using lattices in SL(3,ℝ).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/MeasureTheory/Measure/Haar`, `Mathlib/Topology/Algebra/PontryaginDual.lean`, `Mathlib/MeasureTheory/Group/FoelnerFilter.lean`; little support for unitary representations, Peter-Weyl and amenability.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
