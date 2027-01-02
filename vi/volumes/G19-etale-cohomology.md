# G19 Étale Cohomology

Trang này bằng tiếng Anh: [English](../../volumes/G19-etale-cohomology.md).

[Awesome Math 3.0](../README.md) / [Hình học và tôpô](../shelves/G-geometry-and-topology.md) / G19

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [G14 Đối đồng điều của lược đồ](../volumes/G14-cohomology-of-schemes.md).

Đọc tiếp: [A26 Representations of Finite Groups of Lie Type](../volumes/A26-finite-groups-of-lie-type.md), [T12 Galois Representations](../volumes/T12-galois-representations.md), [X9 Motives](../volumes/X9-motives.md).

## Vì sao nên đọc

Weil saw that the numbers of points of a variety over finite fields would follow from a cohomology theory with a Lefschetz fixed point formula. This volume builds that theory, étale cohomology, and you will use it to count points and to prove that the zeta function of a variety is rational.

**Cột mốc.** The Grothendieck-Lefschetz trace formula, with the rationality of the zeta function of a variety over a finite field as its corollary.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Cohomologie Etale: Séminaire de Géométrie Algébrique du Bois-Marie SGA 4 1/2](https://publications.ias.edu/sites/default/files/Number32.pdf) - Pierre Deligne, 1977, sách (miễn phí), Springer Berlin Heidelberg. [doi](https://doi.org/10.1007/BFb0091516). Deligne's seminar volume, in French, that collects the inputs of étale cohomology, the trace formula and the proof of the rationality of zeta functions in a shorter form than SGA 4 and SGA 5.
- [Etale Cohomology and the Weil Conjecture](https://doi.org/10.1007/978-3-662-02541-3) - Eberhard Freitag và Reinhardt Kiehl, 1988, sách, Springer Berlin Heidelberg. Builds l-adic cohomology and the trace formula and gives Deligne's proof of the Riemann hypothesis over finite fields in full, the material of chapters 9 to 11.
- [Etale Cohomology](https://doi.org/10.1515/9781400883981) - James S. Milne, 1980, sách, Princeton University Press. A book on étale morphisms, sites, étale sheaves, base change theorems, Poincaré duality and the Lefschetz trace formula, with full proofs for schemes.

## Các chương trong kế hoạch

1 Étale morphisms; 2 Sites and the étale topology; 3 Étale sheaves and their cohomology; 4 Galois cohomology as étale cohomology of a point; 5 The cohomology of curves; 6 The proper base change theorem; 7 Smooth base change and purity; 8 Poincaré duality; 9 l-adic sheaves; 10 The Lefschetz trace formula; 11 The Weil conjectures, and Deligne's proof of the Riemann hypothesis in outline.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Cohomologie Etale: Séminaire de Géométrie Algébrique du Bois-Marie SGA 4 1/2](https://publications.ias.edu/sites/default/files/Number32.pdf) - Pierre Deligne, 1977, sách (miễn phí), Springer Berlin Heidelberg. [doi](https://doi.org/10.1007/BFb0091516). Deligne's seminar volume, in French, that collects the inputs of étale cohomology, the trace formula and the proof of the rationality of zeta functions in a shorter form than SGA 4 and SGA 5.
- [Etale Cohomology](https://doi.org/10.1515/9781400883981) - James S. Milne, 1980, sách, Princeton University Press. A book on étale morphisms, sites, étale sheaves, base change theorems, Poincaré duality and the Lefschetz trace formula, with full proofs for schemes.
- [Etale Cohomology and the Weil Conjecture](https://doi.org/10.1007/978-3-662-02541-3) - Eberhard Freitag và Reinhardt Kiehl, 1988, sách, Springer Berlin Heidelberg. Builds l-adic cohomology and the trace formula and gives Deligne's proof of the Riemann hypothesis over finite fields in full, the material of chapters 9 to 11.
- [Lectures on Etale Cohomology](https://www.jmilne.org/math/CourseNotes/LEC.pdf) - James S. Milne, 2013, bài giảng (miễn phí). Free course notes (version 2.21) that teach étale cohomology on varieties with heuristic arguments and end with the proof of the Weil conjectures by Grothendieck and Deligne, a first reading for G19.

## Nguồn trong kế hoạch

Milne, Étale Cohomology (1980); Milne, Lectures on Étale Cohomology (online); Freitag and Kiehl, Étale Cohomology and the Weil Conjecture (1988); Deligne, SGA 4½ (1977).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **James S. Milne** - Các tập: [F14](../volumes/F14-monoidal-categories.md), [A11](../volumes/A11-algebraic-groups.md), [G14](../volumes/G14-cohomology-of-schemes.md), [G19](../volumes/G19-etale-cohomology.md), [T6](../volumes/T6-class-field-theory.md), [T10](../volumes/T10-abelian-varieties.md). Số công trình được trích dẫn: 8.

## Nghiên cứu gần đây trong kế hoạch

The pro-étale site (Bhatt and Scholze, 2015). Diamonds and the étale cohomology of perfectoid spaces (Scholze). The geometrization of the local Langlands correspondence (Fargues and Scholze, 2021). Étale sites, the pro-étale site and l-adic cohomology in Mathlib.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/AlgebraicGeometry/Sites` (`Etale.lean`, `Proetale.lean`, `ElladicCohomology.lean`), `Mathlib/AlgebraicGeometry/Morphisms/Etale.lean`, `Mathlib/CategoryTheory/Sites`. There is no proper base change and no trace formula.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
