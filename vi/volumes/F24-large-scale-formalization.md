# F24 Large-Scale Formalization

Trang này bằng tiếng Anh: [English](../../volumes/F24-large-scale-formalization.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F24

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [F7 Lý thuyết kiểu](../volumes/F7-type-theory.md), [A10 Đại số đồng điều](../volumes/A10-homological-algebra.md).

Đọc tiếp: [X13 Mathematics and Machine Learning](../volumes/X13-mathematics-and-machine-learning.md).

## Vì sao nên đọc

Since 2020, research mathematics has been checked by computer within months of its discovery, in projects of dozens of people. This volume teaches how such a project works: how to design definitions that scale, how to plan with a blueprint, and what the large projects of the last twenty years have taught.

**Cột mốc.** The blueprint method: a research paper turned into a dependency graph of Lean statements and carried to a complete formal proof, with the formalization of the polynomial Freiman-Ruzsa theorem (2023) as the worked case.

## Các chương trong kế hoạch

1 What a formal proof is worth: trusted kernels and the de Bruijn criterion; 2 The four colour theorem and the odd order theorem in Coq; 3 Flyspeck and the Kepler conjecture; 4 Libraries at scale: the design of Mathlib, its algebraic hierarchy and its maintenance; 5 Blueprints and dependency graphs; 6 The liquid tensor experiment; 7 The polynomial Freiman-Ruzsa theorem, from proof to formal proof in weeks; 8 Fermat's Last Theorem in Lean: the plan and the state of the project; 9 Collaborative mathematics: the equational theories project; 10 Proofs that need computation: certified computation and the busy beaver value BB(5); 11 Automation in large projects; 12 Open problems of the field.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [What is the point of computers? A question for pure mathematicians](https://doi.org/10.4171/ICM2022/166) - Kevin Buzzard, 2023, bài báo hội nghị (miễn phí), International Congress of Mathematicians, 2022 July 6-14. An ICM 2022 address that argues computer proof assistants will help prove theorems in pure mathematics and help teach it, with examples from Lean and Mathlib.
- [Mathematics and the formal turn](https://doi.org/10.1090/bull/1832) - Jeremy Avigad, 2024, bài báo (miễn phí), Bulletin of the American Mathematical Society. A survey of the ways that formal proof, proof assistants and related tools can help mathematicians, from checking proofs to search and the communication of mathematics.
- [The Equational Theories Project: Advancing Collaborative Mathematical Research at Scale](https://arxiv.org/abs/2512.07087) - Matthew Bolan, Joachim Breitner và cs., 2025, bản thảo (miễn phí). Reports how a large online team settled all 22,028,942 implications between 4694 equational laws of magmas, with human and automated proofs checked in Lean.

## Nguồn trong kế hoạch

Avigad, Mathematics and the formal turn, Bull. AMS (2024); Buzzard, What is the point of computers? A question for pure mathematicians (ICM 2022); The mathlib Community, The Lean Mathematical Library (CPP 2020).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [The Equational Theories Project: Advancing Collaborative Mathematical Research at Scale](https://arxiv.org/abs/2512.07087) - Matthew Bolan, Joachim Breitner và cs., 2025, bản thảo (miễn phí). Reports how a large online team settled all 22,028,942 implications between 4694 equational laws of magmas, with human and automated proofs checked in Lean.
- [Mathematics and the formal turn](https://doi.org/10.1090/bull/1832) - Jeremy Avigad, 2024, bài báo (miễn phí), Bulletin of the American Mathematical Society. A survey of the ways that formal proof, proof assistants and related tools can help mathematicians, from checking proofs to search and the communication of mathematics.
- [What is the point of computers? A question for pure mathematicians](https://doi.org/10.4171/ICM2022/166) - Kevin Buzzard, 2023, bài báo hội nghị (miễn phí), International Congress of Mathematicians, 2022 July 6-14. An ICM 2022 address that argues computer proof assistants will help prove theorems in pure mathematics and help teach it, with examples from Lean and Mathlib.

### Nghiên cứu gần đây trong kế hoạch

The odd order theorem in Coq (Gonthier and others, 2012); the formal proof of the Kepler conjecture (Flyspeck, completed 2014, published 2017); the liquid tensor experiment, which checked a theorem of Clausen and Scholze in Lean (completed 2022); the end of the port of Mathlib to Lean 4 (2023); the proof of the polynomial Freiman-Ruzsa conjecture by Gowers, Green, Manners and Tao (November 2023) and its formalization in Lean in about three weeks; the project led by Kevin Buzzard, begun in 2024, to formalize a proof of Fermat's Last Theorem and reduce it to results known in the 1980s; the equational theories project (2024) that settled all implications between thousands of laws of magmas; the value BB(5) = 47,176,870 with a proof checked in Coq (2024).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

The library as a whole is the object of study; the chapters use `Mathlib/Condensed` (from the liquid tensor experiment), `Mathlib/Combinatorics/Additive` (`PluenneckeRuzsa.lean`, `RuzsaCovering.lean`, `ApproximateSubgroup.lean`), `Mathlib/NumberTheory/FLT` (exponents 3 and 4) and `Mathlib/Tactic`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
