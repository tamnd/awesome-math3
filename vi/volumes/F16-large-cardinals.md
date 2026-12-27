# F16 Large Cardinals and Inner Models

Trang này bằng tiếng Anh: [English](../../volumes/F16-large-cardinals.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F16

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [F9 Phương pháp forcing](../volumes/F9-forcing.md).

## Vì sao nên đọc

Large cardinal axioms are the strongest axioms that set theorists use, and they form a single scale of strength on which almost every natural theory sits. They decide questions that ZFC leaves open, such as the determinacy of projective games, and the inner model program builds for each of them a canonical universe like L.

**Cột mốc.** The theorem of Martin and Steel: if there are infinitely many Woodin cardinals, then every projective set of reals is determined, and so every projective set is Lebesgue measurable.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Handbook of Set Theory](https://doi.org/10.1007/978-1-4020-5764-9) - 2010, sách, Springer. Three volumes of surveys by the researchers of the field, with long chapters on large cardinals, determinacy, forcing axioms and inner models.

## Các chương trong kế hoạch

1 Measurable cardinals and elementary embeddings; 2 Kunen's inconsistency and the top of the hierarchy; 3 Strong and supercompact cardinals; 4 Indestructibility and forcing axioms: PFA and Martin's maximum; 5 Inner models: L[U] and the Dodd-Jensen core model; 6 Fine structure and mice; 7 Woodin cardinals and projective determinacy; 8 The core model induction; 9 Woodin's HOD dichotomy and the Ultimate L program; 10 The Ultrapower Axiom; 11 Forcing axioms and the size of the continuum; 12 Open problems: inner models for a supercompact cardinal and the HOD conjecture.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Handbook of Set Theory](https://doi.org/10.1007/978-1-4020-5764-9) - 2010, sách, Springer. Three volumes of surveys by the researchers of the field, with long chapters on large cardinals, determinacy, forcing axioms and inner models.
- [An Outline of Inner Model Theory](https://doi.org/10.1007/978-1-4020-5764-9_20) - John R. Steel, 2010, chương sách, Handbook of Set Theory. The survey of fine structure, iteration trees and mice that the plan of F16 calls the map of inner model theory.

## Nguồn trong kế hoạch

Kanamori, The Higher Infinite (2003); Foreman and Kanamori (eds.), Handbook of Set Theory (2010); Jech, Set Theory (2003).

### Nghiên cứu gần đây trong kế hoạch

The theorem of Asperó and Schindler (2021) that Martin's maximum ++ implies Woodin's axiom (*); Woodin's HOD dichotomy theorem and his HOD conjecture, open; the Ultimate L program and its axiom V = Ultimate L, proposed by Woodin; Goldberg's Ultrapower Axiom and its consequences for the order of supercompact cardinals (his book, 2022); Sargsyan's work on the core model induction and hod mice; the equiconsistency of PFA with a supercompact cardinal, open in one direction; Steel's handbook outline of inner model theory (2010), still the map of the field.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/SetTheory/Cardinal` (`Regular.lean`, `Cofinality`), `Mathlib/Order/Filter/Ultrafilter`. An elementary embedding of the universe is a class map, which Lean can state for `ZFSet` only as a schema; math3-lean states measurable cardinals through ultrafilters, and the other large cardinal axioms are stated with a written reason.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
