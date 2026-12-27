# T14 p-adic Hodge Theory

Trang này bằng tiếng Anh: [English](../../volumes/T14-p-adic-hodge-theory.md).

[Awesome Math 3.0](../README.md) / [Lý thuyết số](../shelves/T-number-theory.md) / T14

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [T12 Galois Representations](../volumes/T12-galois-representations.md).

Đọc tiếp: [A27 The Homological Conjectures](../volumes/A27-homological-conjectures.md).

## Vì sao nên đọc

The p-adic Galois representations that come from geometry have a special shape, which Fontaine described with his period rings. Scholze's perfectoid spaces turned that theory into a new geometry, which proved the direct summand conjecture (A27), the local Langlands correspondence anew, and many cases of modularity. This volume goes from Tate's first decomposition to prismatic cohomology.

**Cột mốc.** The theorem of Colmez and Fontaine (2000): weakly admissible filtered $\varphi$-modules are admissible, so they correspond exactly to crystalline representations.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Berkeley Lectures on p-adic Geometry](https://doi.org/10.1515/9780691202150) - Peter Scholze và Jared Weinstein, 2020, sách, Princeton University Press. The lectures of Scholze at Berkeley in 2014 on perfectoid spaces, diamonds and the Fargues-Fontaine curve, written up with Weinstein.

## Các chương trong kế hoạch

1 Tate's Hodge-Tate decomposition; 2 Fontaine's period rings; 3 De Rham, crystalline and semistable representations; 4 Weakly admissible implies admissible; 5 The comparison theorems (Faltings, Tsuji); 6 Perfectoid fields and tilting; 7 Perfectoid spaces; 8 The Fargues-Fontaine curve; 9 Prismatic cohomology; 10 A first look at the p-adic Langlands correspondence for $\mathrm{GL}_2(\mathbb{Q}_p)$.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Berkeley Lectures on p-adic Geometry](https://doi.org/10.1515/9780691202150) - Peter Scholze và Jared Weinstein, 2020, sách, Princeton University Press. The lectures of Scholze at Berkeley in 2014 on perfectoid spaces, diamonds and the Fargues-Fontaine curve, written up with Weinstein.
- [Construction des représentations p-adiques semi-stables](https://doi.org/10.1007/s002220000042) - Pierre Colmez và Jean-Marc Fontaine, 2000, bài báo, Inventiones Mathematicae. In French. The proof that weakly admissible filtered modules are admissible, the milestone of the volume.
- [Prisms and prismatic cohomology](https://doi.org/10.4007/annals.2022.196.3.5) - Bhargav Bhatt và Peter Scholze, 2022, bài báo, Annals of Mathematics. Defines prisms and prismatic cohomology, a p-adic cohomology that specializes to the crystalline, de Rham and étale theories.
- [CMI Summer School notes on p-adic Hodge theory](https://math.stanford.edu/~conrad/papers/notes.pdf) - Olivier Brinon và Brian Conrad, 2009, bài giảng (miễn phí), Clay Mathematics Institute Summer School 2009, preliminary version. Free notes that build the period rings, Hodge-Tate, de Rham and crystalline representations and filtered phi-modules from the start, with many examples from Tate modules.

## Nguồn trong kế hoạch

Brinon and Conrad, CMI Summer School notes on p-adic Hodge theory (2009); Fontaine and Ouyang, Theory of p-adic Galois Representations (draft); Scholze and Weinstein, Berkeley Lectures on p-adic Geometry (2020).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [Peter Scholze](https://people.mpim-bonn.mpg.de/scholze/) - Sinh năm 1987, Arithmetic geometry. Defined perfectoid fields and spaces and their tilts, and set the challenge of the liquid tensor experiment in Lean. Các tập: [A10](../volumes/A10-homological-algebra.md), [A21](../volumes/A21-representations-of-p-adic-groups.md), [A33](../volumes/A33-trace-methods.md), [G13](../volumes/G13-schemes.md), [G14](../volumes/G14-cohomology-of-schemes.md), [T5](../volumes/T5-local-fields.md), [T8](../volumes/T8-diophantine-approximation.md), [T14](../volumes/T14-p-adic-hodge-theory.md) và 2 tập khác. Số công trình được trích dẫn: 13.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Prisms and prismatic cohomology](https://doi.org/10.4007/annals.2022.196.3.5) - Bhargav Bhatt và Peter Scholze, 2022, bài báo, Annals of Mathematics. Defines prisms and prismatic cohomology, a p-adic cohomology that specializes to the crystalline, de Rham and étale theories.

### Nghiên cứu gần đây trong kế hoạch

Perfectoid spaces (Scholze, 2012); the Fargues-Fontaine curve (2018); integral p-adic Hodge theory (Bhatt, Morrow and Scholze, 2018 and 2019); prisms and prismatic cohomology (Bhatt and Scholze, 2022) and the prismatization of Drinfeld and of Bhatt and Lurie; the geometrization of the local Langlands correspondence (Fargues and Scholze, 2021); the p-adic Langlands correspondence for $\mathrm{GL}_2(\mathbb{Q}_p)$ (Colmez, 2010) and the categorical form of Emerton, Gee and Hellmann.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/RingTheory/Perfectoid` (`FontaineTheta.lean`, `BDeRham.lean`, `Untilt.lean`), `Mathlib/RingTheory/WittVector`, `Mathlib/NumberTheory/Padics`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
