# F10 Topos Theory

Trang này bằng tiếng Anh: [English](../../volumes/F10-topos-theory.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F10

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [F2 Logic](../volumes/F2-logic.md), [F6 Lý thuyết phạm trù](../volumes/F6-category-theory.md).

Đọc tiếp: [F23 Univalent Foundations](../volumes/F23-univalent-foundations.md).

## Vì sao nên đọc

A topos is a universe of sets that vary, over a space, a site or a logical theory. Sheaf theory in geometry and forcing in logic turn out to be one construction, and each topos has an internal logic in which you can reason as with sets. This volume is the base of F23 and of condensed mathematics (X6).

**Cột mốc.** Every geometric theory has a classifying topos; as the first use, Cohen's independence of the continuum hypothesis as a fact about a topos of sheaves.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Theories, Sites, Toposes](https://doi.org/10.1093/oso/9780198758914.001.0001) - Olivia Caramello, 2018, sách, Oxford University Press. Shows how one classifying topos can have many sites, and uses this to move results between different theories of the same topos.
- [Higher Topos Theory](https://doi.org/10.1515/9781400830558) - Jacob Lurie, 2009, sách, Princeton University Press. Builds the theory of infinity-categories with quasicategories and defines infinity-toposes, which F10 meets as the higher form of a Grothendieck topos.
- [Sketches of an Elephant: A Topos Theory Compendium](https://doi.org/10.1093/oso/9780198515982.001.0001) - Peter T. Johnstone, 2002, sách, Oxford University Press. A compendium in several volumes that treats toposes from the sides of categories, geometry and logic, with classifying toposes and geometric morphisms.

## Các chương trong kế hoạch

1 Presheaf categories as universes of varying sets; 2 Grothendieck topologies and sites; 3 Sheaves on a site and sheafification; 4 Giraud's theorem; 5 Elementary toposes and the subobject classifier; 6 Internal logic and Kripke-Joyal semantics; 7 Geometric morphisms and points; 8 Lawvere-Tierney topologies; 9 Forcing as sheaves: Cohen's topos; 10 Geometric theories and classifying toposes; 11 Realizability and the effective topos; 12 Toposes in Mathlib.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Sketches of an Elephant: A Topos Theory Compendium](https://doi.org/10.1093/oso/9780198515982.001.0001) - Peter T. Johnstone, 2002, sách, Oxford University Press. A compendium in several volumes that treats toposes from the sides of categories, geometry and logic, with classifying toposes and geometric morphisms.
- [Higher Topos Theory](https://doi.org/10.1515/9781400830558) - Jacob Lurie, 2009, sách, Princeton University Press. Builds the theory of infinity-categories with quasicategories and defines infinity-toposes, which F10 meets as the higher form of a Grothendieck topos.
- [Theories, Sites, Toposes](https://doi.org/10.1093/oso/9780198758914.001.0001) - Olivia Caramello, 2018, sách, Oxford University Press. Shows how one classifying topos can have many sites, and uses this to move results between different theories of the same topos.
- [Pyknotic objects, I. Basic notions](https://arxiv.org/abs/1904.09966) - Clark Barwick và Peter Haine, 2019, bản thảo (miễn phí). Defines pyknotic sets as sheaves on a site of compact spaces, a variant of the condensed sets of Clausen and Scholze, and gives their first properties.

## Nguồn trong kế hoạch

Mac Lane and Moerdijk, Sheaves in Geometry and Logic (1992); Johnstone, Sketches of an Elephant (2002); Caramello, Theories, Sites, Toposes (2017).

### Nghiên cứu gần đây trong kế hoạch

Lurie's higher topos theory (2009) and its use across algebraic geometry and topology; Shulman's theorem that every (∞,1)-topos models homotopy type theory with univalent universes (2019); condensed sets (Clausen and Scholze, 2019) and pyknotic sets (Barwick and Haine, 2019), which use sheaves on a site of profinite sets in place of topological spaces; Caramello's program of toposes as bridges between theories (2017); the definition of the subobject classifier of a category of sheaves in Mathlib (2026).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/CategoryTheory/Sites` (sites, sheaves, sheafification, `Point`), `Mathlib/CategoryTheory/Topos/Sheaf.lean` (the subobject classifier of a category of sheaves), `Mathlib/CategoryTheory/Subobject/Classifier`, `Mathlib/CategoryTheory/Closed`, `Mathlib/Order/Heyting`. Classifying toposes and realizability are not in Mathlib.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
