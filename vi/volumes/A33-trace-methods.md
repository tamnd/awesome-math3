# A33 Trace Methods

Trang này bằng tiếng Anh: [English](../../volumes/A33-trace-methods.md).

[Awesome Math 3.0](../README.md) / [Đại số](../shelves/A-algebra.md) / A33

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [A13 Algebraic K-Theory](../volumes/A13-algebraic-k-theory.md), [X1 Higher Categories](../volumes/X1-higher-categories.md).

## Vì sao nên đọc

Algebraic K-theory is hard to compute. The cyclotomic trace maps it to topological cyclic homology, which is computable, and for many rings the map is close to an isomorphism. Since the reformulation of Nikolaus and Scholze (2018) these methods have computed K-groups that were out of reach and led to the prismatic cohomology of Bhatt, Morrow and Scholze.

**Cột mốc.** The Dundas-Goodwillie-McCarthy theorem: for a nilpotent extension of rings, the relative K-theory equals the relative topological cyclic homology.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [The Local Structure of Algebraic K-Theory](https://doi.org/10.1007/978-1-4471-4393-2) - Bjørn Ian Dundas, Thomas G. Goodwillie và cs., 2012, sách, Springer London. A book on the cyclotomic trace, with the proof that relative K-theory and relative topological cyclic homology agree for nilpotent extensions.

## Các chương trong kế hoạch

1 K-theory of stable infinity-categories; 2 Hochschild and cyclic homology; 3 Topological Hochschild homology; 4 The circle action; 5 Cyclotomic spectra in the sense of Nikolaus and Scholze; 6 Topological cyclic homology and the cyclotomic trace; 7 The Dundas-Goodwillie-McCarthy theorem; 8 The K-theory of truncated polynomial rings and of local fields; 9 Rigidity for henselian pairs; 10 Localizing invariants and excision; 11 Syntomic cohomology and its link to prismatic cohomology; 12 Open problems: K-theory of $\mathbb{Z}/p^n$ and of $\mathbb{Z}$.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [The Local Structure of Algebraic K-Theory](https://doi.org/10.1007/978-1-4471-4393-2) - Bjørn Ian Dundas, Thomas G. Goodwillie và cs., 2012, sách, Springer London. A book on the cyclotomic trace, with the proof that relative K-theory and relative topological cyclic homology agree for nilpotent extensions.
- [On topological cyclic homology](https://doi.org/10.4310/ACTA.2018.v221.n2.a1) - Thomas Nikolaus và Peter Scholze, 2018, bài báo (miễn phí), Acta Mathematica. Defines topological cyclic homology with the Tate construction and no genuine equivariant homotopy theory, the form in which the volume uses it.
- [Topological Hochschild homology and integral p-adic Hodge theory](https://doi.org/10.1007/s10240-019-00106-9) - Bhargav Bhatt, Matthew Morrow và cs., 2019, bài báo (miễn phí), Publications mathématiques de l'IHÉS. Uses topological Hochschild homology to define and study integral p-adic cohomology theories, an application of trace methods to arithmetic geometry.
- [K-theory and topological cyclic homology of henselian pairs](https://doi.org/10.1090/jams/961) - Dustin Clausen, Akhil Mathew và cs., 2021, bài báo (miễn phí), Journal of the American Mathematical Society. Proves that the fibre of the cyclotomic trace is rigid for henselian pairs, which gives many new computations of algebraic K-theory.

## Nguồn trong kế hoạch

Dundas, Goodwillie and McCarthy, The Local Structure of Algebraic K-Theory (2013); Loday, Cyclic Homology (1998); Nikolaus and Scholze, On topological cyclic homology (2018).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Matthew Morrow** - Các tập: [A33](../volumes/A33-trace-methods.md). Số công trình được trích dẫn: 2.
- [Peter Scholze](https://people.mpim-bonn.mpg.de/scholze/) - Sinh năm 1987, Arithmetic geometry. Defined perfectoid fields and spaces and their tilts, and set the challenge of the liquid tensor experiment in Lean. Các tập: [A10](../volumes/A10-homological-algebra.md), [A21](../volumes/A21-representations-of-p-adic-groups.md), [A33](../volumes/A33-trace-methods.md), [G13](../volumes/G13-schemes.md), [G14](../volumes/G14-cohomology-of-schemes.md), [T5](../volumes/T5-local-fields.md), [T8](../volumes/T8-diophantine-approximation.md), [T14](../volumes/T14-p-adic-hodge-theory.md) và 2 tập khác. Số công trình được trích dẫn: 13.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [K-theory and topological cyclic homology of henselian pairs](https://doi.org/10.1090/jams/961) - Dustin Clausen, Akhil Mathew và cs., 2021, bài báo (miễn phí), Journal of the American Mathematical Society. Proves that the fibre of the cyclotomic trace is rigid for henselian pairs, which gives many new computations of algebraic K-theory.

### Nghiên cứu gần đây trong kế hoạch

The reformulation of topological cyclic homology by Nikolaus and Scholze (2018); integral p-adic Hodge theory through topological Hochschild homology (Bhatt, Morrow and Scholze, 2019); the rigidity theorem for henselian pairs (Clausen, Mathew and Morrow, 2021); excision and pullback squares for localizing invariants (Land and Tamme, 2019); Weibel's conjecture (Kerz, Strunk and Tamme, 2018); the computation of the K-theory of $\mathbb{Z}/p^n$ by Antieau, Krause and Nikolaus; the counterexamples to the telescope conjecture from algebraic K-theory (Burklund, Hahn, Levy and Schlank, 2023).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support. Spectra and topological Hochschild homology are not in Mathlib; the main theorems are stated with a written reason.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
