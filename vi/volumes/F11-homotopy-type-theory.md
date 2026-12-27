# F11 Homotopy Type Theory

Trang này bằng tiếng Anh: [English](../../volumes/F11-homotopy-type-theory.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F11

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [F7 Lý thuyết kiểu](../volumes/F7-type-theory.md), [G5 Tôpô đại số](../volumes/G5-algebraic-topology.md).

Đọc tiếp: [F23 Univalent Foundations](../volumes/F23-univalent-foundations.md).

## Vì sao nên đọc

In homotopy type theory a proof of an equality is a path, and types behave like spaces. You can compute homotopy groups of spheres by writing programs, and isomorphic structures are equal by an axiom. It is a second foundation of mathematics beside sets and the type theory of Lean.

**Cột mốc.** The Freudenthal suspension theorem in homotopy type theory, and its corollary $\pi_n(S^n) \simeq \mathbb{Z}$ for all $n \geq 1$.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Introduction to Homotopy Type Theory](https://doi.org/10.1017/9781108933568) - Egbert Rijke, 2025, sách (miễn phí), Cambridge University Press. A first textbook on dependent type theory and univalent mathematics with more than 200 exercises; the arXiv version of 2022 is free.

## Các chương trong kế hoạch

1 Martin-Löf type theory and identity types; 2 Paths, transport and the groupoid laws; 3 Homotopies, equivalences and contractible types; 4 The univalence axiom and function extensionality; 5 Propositions, sets and the hierarchy of n-types; 6 Higher inductive types: the circle, suspensions, pushouts; 7 Truncations and the image factorization; 8 The fundamental group of the circle; 9 Covering spaces and the Hopf fibration; 10 The Freudenthal suspension theorem; 11 Univalent mathematics: the structure identity principle; 12 Homotopy type theory and Lean.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Introduction to Homotopy Type Theory](https://doi.org/10.1017/9781108933568) - Egbert Rijke, 2025, sách (miễn phí), Cambridge University Press. A first textbook on dependent type theory and univalent mathematics with more than 200 exercises; the arXiv version of 2022 is free.
- [Calculating the Fundamental Group of the Circle in Homotopy Type Theory](https://doi.org/10.1109/LICS.2013.28) - Daniel R. Licata và Michael Shulman, 2013, bài báo hội nghị, 2013 28th Annual ACM/IEEE Symposium on Logic in Computer Science. Proves in homotopy type theory that the loop space of the circle is the integers, with the encode and decode method that later proofs use.
- [On the homotopy groups of spheres in homotopy type theory](https://arxiv.org/abs/1606.05916) - Guillaume Brunerie, 2016, luận án (miễn phí). The PhD thesis that defines the Brunerie number and proves in homotopy type theory that the fourth homotopy group of the 3-sphere has order 2.
- [A type theory for synthetic infty-categories](https://arxiv.org/abs/1705.07442) - Emily Riehl và Michael Shulman, 2017, bản thảo (miễn phí). Adds shapes and directed paths to homotopy type theory, so that one can define and prove results about infinity-categories inside type theory.
- [All (∞,1)-toposes have strict univalent universes](https://arxiv.org/abs/1904.07004) - Michael Shulman, 2019, bản thảo (miễn phí). Proves that every Grothendieck (∞,1)-topos has a Quillen model category that interprets homotopy type theory with strict univalent universes.

## Nguồn trong kế hoạch

The Univalent Foundations Program, Homotopy Type Theory (2013); Rijke, Introduction to Homotopy Type Theory (2022); Hatcher, Algebraic Topology (2002), for the classical side.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Michael Shulman** - Các tập: [F7](../volumes/F7-type-theory.md), [F11](../volumes/F11-homotopy-type-theory.md), [F23](../volumes/F23-univalent-foundations.md). Số công trình được trích dẫn: 4.

### Nghiên cứu gần đây trong kế hoạch

The Homotopy Type Theory book (2013); the proof that $\pi_1(S^1) \simeq \mathbb{Z}$ by Licata and Shulman (2013); Brunerie's proof that $\pi_4(S^3) \simeq \mathbb{Z}/2$ (thesis, 2016), and the later computation in Cubical Agda that the Brunerie number is $\pm 2$ (Ljungström and Mörtberg); cubical type theory (Cohen, Coquand, Huber and Mörtberg, 2018) and Cubical Agda, in which univalence computes; Shulman's models in every (∞,1)-topos (2019); synthetic ∞-categories in simplicial type theory (Riehl and Shulman, 2017). F23 takes these further.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Lean 4 has definitional proof irrelevance: its equality `a = b` is a proposition, and any two proofs of it are equal. Univalence would give two different proofs of `Bool = Bool`, one from each self-equivalence of `Bool`, so univalence is inconsistent with Lean and the synthetic theorems of F11 cannot be Lean theorems about Lean types. The Lean target is a written reason (D6) for each synthetic statement, and a model in Lean for the semantic ones: Kan complexes in `Mathlib/AlgebraicTopology/SimplicialSet` (`KanComplex`), `Mathlib/AlgebraicTopology/Quasicategory`, and the classical facts in `Mathlib/Topology/Homotopy` and `Mathlib/AlgebraicTopology/FundamentalGroupoid`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
