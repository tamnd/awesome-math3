# A24 Asymptotic Group Theory

Trang này bằng tiếng Anh: [English](../../volumes/A24-asymptotic-group-theory.md).

[Awesome Math 3.0](../README.md) / [Đại số](../shelves/A-algebra.md) / A24

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [A15 Lý thuyết nhóm hữu hạn](../volumes/A15-finite-group-theory.md), [D8 Additive Combinatorics](../volumes/D8-additive-combinatorics.md).

## Vì sao nên đọc

Pick two random elements of a large finite simple group: they almost always generate it. Multiply a set by itself a few times: it grows fast unless it is close to a subgroup. This volume studies large groups by probability, counting and additive combinatorics, and ends with the expansion of Cayley graphs.

**Cột mốc.** The structure theorem for approximate groups (Breuillard, Green and Tao, 2012): every finite $K$-approximate group is covered by $O_K(1)$ translates of a coset nilprogression of bounded rank and step.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Expansion in Finite Simple Groups of Lie Type](https://doi.org/10.1090/gsm/164) - Terence Tao, 2015, sách, American Mathematical Society. Lectures on expander graphs from finite simple groups, with product theorems, quasirandom groups and the Bourgain-Gamburd method.
- [Additive Combinatorics](https://doi.org/10.1017/CBO9780511755149) - Terence Tao và Van H. Vu, 2006, sách, Cambridge University Press. Gives the sum set estimates and approximate group methods that the growth theorems in groups of Lie type use.
- [Subgroup Growth](https://doi.org/10.1007/978-3-0348-8965-0) - Alexander Lubotzky và Dan Segal, 2003, sách, Birkhäuser Basel. Counts the subgroups of finite index of a group, with the characterization of groups of polynomial subgroup growth and many tools from finite and profinite groups.

## Các chương trong kế hoạch

1 Counting subgroups and subgroup growth; 2 Random generation of finite simple groups; 3 Character bounds and the Witten zeta function; 4 Word maps and Waring problems for groups; 5 Quasirandom groups; 6 Product theorems and Helfgott's theorem for $\mathrm{SL}_2(p)$; 7 Growth in groups of Lie type; 8 Approximate groups and the Breuillard-Green-Tao theorem; 9 Expansion and the Bourgain-Gamburd method; 10 Diameters of Cayley graphs and Babai's conjecture; 11 Random walks on finite groups and the cutoff phenomenon; 12 Random groups in Gromov's density model.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Subgroup Growth](https://doi.org/10.1007/978-3-0348-8965-0) - Alexander Lubotzky và Dan Segal, 2003, sách, Birkhäuser Basel. Counts the subgroups of finite index of a group, with the characterization of groups of polynomial subgroup growth and many tools from finite and profinite groups.
- [Additive Combinatorics](https://doi.org/10.1017/CBO9780511755149) - Terence Tao và Van H. Vu, 2006, sách, Cambridge University Press. Gives the sum set estimates and approximate group methods that the growth theorems in groups of Lie type use.
- [Expansion in Finite Simple Groups of Lie Type](https://doi.org/10.1090/gsm/164) - Terence Tao, 2015, sách, American Mathematical Society. Lectures on expander graphs from finite simple groups, with product theorems, quasirandom groups and the Bourgain-Gamburd method.
- [Growth and generation in SL_2(Z/pZ)](https://doi.org/10.4007/annals.2008.167.601) - Harald A. Helfgott, 2008, bài báo (miễn phí), Annals of Mathematics. Proves that every generating set of SL(2) over a prime field grows fast under multiplication, the first product theorem and the start of expansion in groups of Lie type.
- [The Ore conjecture](https://doi.org/10.4171/JEMS/220) - Martin W. Liebeck, E. A. O'Brien và cs., 2010, bài báo, Journal of the European Mathematical Society. Proves that every element of a finite nonabelian simple group is a commutator, with character methods and computer work for the groups of Lie type.

## Nguồn trong kế hoạch

Lubotzky and Segal, Subgroup Growth (2003); Tao, Expansion in Finite Simple Groups of Lie Type (2015); Tao and Vu, Additive Combinatorics (2006).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- [Terence Tao](https://www.math.ucla.edu/~tao/) - Sinh năm 1975, Harmonic analysis, partial differential equations and combinatorics. Writes textbooks and lecture notes on real analysis, measure theory and harmonic analysis that the analysis volumes cite, and works on dispersive equations and additive combinatorics. Các tập: [S20](../volumes/S20-sequences-and-series.md), [F1](../volumes/F1-proofs.md), [F4](../volumes/F4-formal-mathematics.md), [F8](../volumes/F8-model-theory.md), [F22](../volumes/F22-proof-mining.md), [F24](../volumes/F24-large-scale-formalization.md), [A2](../volumes/A2-advanced-linear-algebra.md), [A24](../volumes/A24-asymptotic-group-theory.md) và 20 tập khác. Số công trình được trích dẫn: 29.

## Nghiên cứu gần đây trong kế hoạch

Helfgott's product theorem for $\mathrm{SL}_2(p)$ (2008) and the expansion theorem of Bourgain and Gamburd (2008); the structure of approximate groups (Breuillard, Green and Tao, 2012); growth in groups of Lie type of bounded rank (Pyber and Szabó, 2016); the Waring problem for finite simple groups (Larsen, Shalev and Tiep, 2011); the Ore conjecture (Liebeck, O'Brien, Shalev and Tiep, 2010); the quasipolynomial diameter bound for symmetric groups (Helfgott and Seress, 2014); Babai's conjecture for classical groups of high rank with random generators (Eberhard and Jezernik).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support: `Mathlib/Combinatorics/Additive` (`ApproximateSubgroup.lean`), `Mathlib/GroupTheory`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
