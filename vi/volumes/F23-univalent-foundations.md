# F23 Univalent Foundations

Trang này bằng tiếng Anh: [English](../../volumes/F23-univalent-foundations.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F23

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [F10 Lý thuyết topos](../volumes/F10-topos-theory.md), [F11 Lý thuyết kiểu đồng luân](../volumes/F11-homotopy-type-theory.md), [G10 Lý thuyết đồng luân](../volumes/G10-homotopy-theory.md).

## Vì sao nên đọc

F11 taught homotopy type theory from the inside. This volume asks what it means: which mathematical worlds it describes, how univalence can compute, and how far synthetic homotopy theory and synthetic higher category theory reach. It is the research field where logic, topology and higher categories meet.

**Cột mốc.** Shulman's theorem (2019): every Grothendieck (∞,1)-topos is a model of homotopy type theory with strict univalent universes.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Elements of ∞-Category Theory](https://emilyriehl.github.io/files/elements.pdf) - Emily Riehl và Dominic Verity, 2022, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/9781108936880). Develops ∞-category theory model-independently in an ∞-cosmos, with adjunctions, limits, fibrations and the Yoneda lemma; the authors give a free PDF of the first edition.

## Các chương trong kế hoạch

1 The semantics of dependent type theory: categories with families and natural models; 2 The simplicial set model of univalent foundations; 3 Cubical sets and the model of Cohen, Coquand, Huber and Mörtberg; 4 Cubical type theory: univalence that computes, and canonicity; 5 Higher inductive types in models; 6 Univalent universes in every (∞,1)-topos; 7 Synthetic homotopy theory: Blakers-Massey and $\pi_4(S^3)$; 8 Modal and cohesive type theory; 9 Simplicial type theory and synthetic ∞-categories; 10 Synthetic algebraic geometry; 11 Proof assistants for univalent mathematics; 12 Open problems.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Elements of ∞-Category Theory](https://emilyriehl.github.io/files/elements.pdf) - Emily Riehl và Dominic Verity, 2022, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/9781108936880). Develops ∞-category theory model-independently in an ∞-cosmos, with adjunctions, limits, fibrations and the Yoneda lemma; the authors give a free PDF of the first edition.
- [A Mechanization of the Blakers-Massey Connectivity Theorem in Homotopy Type Theory](https://doi.org/10.1145/2933575.2934545) - Kuen-Bang Hou (Favonia), Eric Finster và cs., 2016, bài báo hội nghị (miễn phí), Proceedings of the 31st Annual ACM/IEEE Symposium on Logic in Computer Science. Proves the Blakers-Massey connectivity theorem in homotopy type theory and checks the proof in Agda, which is an example of classical homotopy theory done synthetically.
- [On the homotopy groups of spheres in homotopy type theory](https://arxiv.org/abs/1606.05916) - Guillaume Brunerie, 2016, luận án (miễn phí), Université de Nice Sophia Antipolis. The PhD thesis that proves π_4(S^3) ≅ ℤ/2ℤ in homotopy type theory, by a constructive proof. Proposition 1.8.8 proves S^m * S^n ≃ S^(m+n+1), Section 1.9 states two cases of the flattening lemma without proof, and Proposition 2.5.5 uses S^1 * S^1 ≃ S^3 for the Hopf fibration.
- [A type theory for synthetic infty-categories](https://arxiv.org/abs/1705.07442) - Emily Riehl và Michael Shulman, 2017, bản thảo (miễn phí). Adds shapes and directed paths to homotopy type theory, so that one can define and prove results about infinity-categories inside type theory.
- [All (∞,1)-toposes have strict univalent universes](https://arxiv.org/abs/1904.07004) - Michael Shulman, 2019, bản thảo (miễn phí). Shows that each Grothendieck (∞,1)-topos is presented by a model category that interprets homotopy type theory with strict univalent universes. First version of 15 April 2019, second version of 26 April 2019. The arXiv page named no journal on 29 December 2026, so the result is not refereed.

## Nguồn trong kế hoạch

Kapulkin and Lumsdaine, The Simplicial Model of Univalent Foundations (after Voevodsky), JEMS (2021); Shulman, All (∞,1)-toposes have strict univalent universes (preprint, 2019); Riehl and Verity, Elements of ∞-Category Theory (2022).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Emily Riehl** - Các tập: [F6](../volumes/F6-category-theory.md), [F10](../volumes/F10-topos-theory.md), [F11](../volumes/F11-homotopy-type-theory.md), [F14](../volumes/F14-monoidal-categories.md), [F23](../volumes/F23-univalent-foundations.md). Số công trình được trích dẫn: 3.
- **Michael Shulman** - Các tập: [F7](../volumes/F7-type-theory.md), [F10](../volumes/F10-topos-theory.md), [F11](../volumes/F11-homotopy-type-theory.md), [F23](../volumes/F23-univalent-foundations.md). Số công trình được trích dẫn: 9.

## Nghiên cứu gần đây trong kế hoạch

The simplicial model (Kapulkin and Lumsdaine, after Voevodsky; published 2021); cubical type theory (Cohen, Coquand, Huber and Mörtberg, 2018), Huber's canonicity theorem and Cubical Agda; Shulman's univalent universes in every (∞,1)-topos (2019); the homotopy-theoretic Blakers-Massey theorem proved in type theory (Favonia, Finster, Licata and Lumsdaine, 2016); Brunerie's $\pi_4(S^3) \simeq \mathbb{Z}/2$ (2016) and the computation of the Brunerie number (Ljungström and Mörtberg); synthetic ∞-categories (Riehl and Shulman, 2017); synthetic algebraic geometry (Cherubini, Coquand and Hutzler); higher observational type theory, in progress; the UniMath library in Rocq (formerly Coq).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

The semantic side has a Lean target: `Mathlib/AlgebraicTopology/SimplicialSet` (`KanComplex`), `Mathlib/AlgebraicTopology/ModelCategory`, `Mathlib/AlgebraicTopology/Quasicategory`, `Mathlib/CategoryTheory/Sites`. The synthetic side cannot be stated in Lean, whose proof irrelevance is inconsistent with univalence (see F11); it is stated with a written reason, with pointers to the Agda and Rocq libraries.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
