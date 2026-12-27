# X3 The Langlands Program

Trang này bằng tiếng Anh: [English](../../volumes/X3-langlands-program.md).

[Awesome Math 3.0](../README.md) / [Hướng nghiên cứu mới](../shelves/X-frontiers.md) / X3

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 500 trang.

## Trước và sau

Đọc trước: [T11 Automorphic Forms](../volumes/T11-automorphic-forms.md), [T12 Galois Representations](../volumes/T12-galois-representations.md).

Đọc tiếp: [X4 Geometric Langlands](../volumes/X4-geometric-langlands.md).

## Vì sao nên đọc

The Langlands program predicts that Galois representations, which carry arithmetic, match automorphic representations, which carry analysis, and that the match respects every natural operation. It contains class field theory, the modularity theorem behind Fermat's Last Theorem and the Sato-Tate conjecture as special cases, and it joins number theory, representation theory and algebraic geometry as no other program does.

**Cột mốc.** The local Langlands correspondence for $\mathrm{GL}_n$ over a $p$-adic field (Harris and Taylor, 2001; Henniart, 2000): a unique family of bijections between irreducible smooth representations of $\mathrm{GL}_n(F)$ and $n$-dimensional Frobenius-semisimple Weil-Deligne representations of $F$, which matches the $L$-factors and $\varepsilon$-factors of pairs.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [The Geometry and Cohomology of Some Simple Shimura Varieties](https://doi.org/10.1515/9781400837205) - Michael Harris và Richard Taylor, 2001, sách, Princeton University Press. Proves the local Langlands correspondence for GL(n) over a p-adic field through the cohomology of some simple Shimura varieties, which is the milestone of the volume and the subject of chapters 3 and 8.
- [Automorphic Forms and Representations](https://doi.org/10.1017/CBO9780511609572) - Daniel Bump, 1997, sách, Cambridge University Press. The first text on automorphic forms on GL(2) that goes from classical modular forms to the representations of the adele group, with the local theory at each place.

## Các chương trong kế hoạch

1 Reciprocity from quadratic reciprocity to class field theory; 2 L-groups and functoriality; 3 The local Langlands correspondence for $\mathrm{GL}_n$ (Harris-Taylor; Henniart); 4 Langlands-Tunnell and base change; 5 The trace formula and endoscopy; 6 The fundamental lemma (Ngô); 7 Function fields: Drinfeld for $\mathrm{GL}_2$, L. Lafforgue for $\mathrm{GL}_n$, V. Lafforgue's automorphic to Galois direction for general reductive groups; 8 Shimura varieties and their cohomology; 9 Modularity lifting and potential automorphy; 10 The geometrization of local Langlands (Fargues-Scholze); 11 Open problems: functoriality, the Ramanujan conjecture, Artin's conjecture.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Automorphic Forms and Representations](https://doi.org/10.1017/CBO9780511609572) - Daniel Bump, 1997, sách, Cambridge University Press. The first text on automorphic forms on GL(2) that goes from classical modular forms to the representations of the adele group, with the local theory at each place.
- [The Geometry and Cohomology of Some Simple Shimura Varieties](https://doi.org/10.1515/9781400837205) - Michael Harris và Richard Taylor, 2001, sách, Princeton University Press. Proves the local Langlands correspondence for GL(n) over a p-adic field through the cohomology of some simple Shimura varieties, which is the milestone of the volume and the subject of chapters 3 and 8.
- [An Introduction to the Trace Formula](https://www.claymath.org/library/cw/arthur/pdf/62.pdf) - James Arthur, 2005, chương sách (miễn phí), Harmonic Analysis, the Trace Formula, and Shimura Varieties. Lecture notes by the main author of the trace formula that go from the Selberg trace formula to the invariant and stable trace formulas, and give the material of chapter 5 on the trace formula and endoscopy.
- [An elementary introduction to the Langlands program](https://doi.org/10.1090/S0273-0979-1984-15237-6) - Stephen Gelbart, 1984, bài báo, Bulletin of the American Mathematical Society. A survey that goes from reciprocity laws and Hecke theory to automorphic representations, L-groups and functoriality, and is a first reading for chapters 1 and 2.

## Nguồn trong kế hoạch

Bump, Automorphic Forms and Representations (1997); Gelbart, An elementary introduction to the Langlands program, Bull. AMS (1984); Harris and Taylor, The Geometry and Cohomology of Some Simple Shimura Varieties (2001).

## Khóa học

- [Geometrization of the local Langlands correspondence](https://people.mpim-bonn.mpg.de/scholze/Geometrization/) - Universität Bonn, Peter Scholze, Winter 2020/21, bài giảng (miễn phí). Notes of 27 lectures on the approach of Fargues and Scholze, which treats the local Langlands correspondence as geometric Langlands on the Fargues-Fontaine curve.

### Nghiên cứu gần đây trong kế hoạch

Ngô's proof of the fundamental lemma (2010); V. Lafforgue's construction of the automorphic to Galois direction for reductive groups over function fields (2018); Scholze's construction of Galois representations attached to torsion classes (2015) and the theorem of Harris, Lan, Taylor and Thorne (2016); the geometrization of the local Langlands correspondence by Fargues and Scholze (2021); the proof of the Sato-Tate conjecture for elliptic curves over totally real fields (Barnet-Lamb, Geraghty, Harris and Taylor, 2011); the modularity of elliptic curves over imaginary quadratic fields in many cases, from the ten-author paper on potential automorphy (2023); the symmetric power functoriality for holomorphic modular forms of Newton and Thorne (2021); the modularity of abelian surfaces in many cases (Boxer, Calegari, Gee and Pilloni, 2021).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/NumberTheory/ModularForms` (congruence subgroups, Eisenstein series, $q$-expansions), `Mathlib/NumberTheory/LSeries`, `Mathlib/RepresentationTheory`, `Mathlib/LinearAlgebra/Matrix/SpecialLinearGroup.lean`. Automorphic representations and the correspondences are not in Mathlib; the FLT project of Buzzard builds part of what chapter 9 needs.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
