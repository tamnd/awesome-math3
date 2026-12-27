# T7 Modular Forms

Trang này bằng tiếng Anh: [English](../../volumes/T7-modular-forms.md).

[Awesome Math 3.0](../README.md) / [Lý thuyết số](../shelves/T-number-theory.md) / T7

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [T3 Lý thuyết số giải tích](../volumes/T3-analytic-number-theory.md), [G6 Mặt Riemann](../volumes/G6-riemann-surfaces.md).

Đọc tiếp: [F18 O-Minimality and Diophantine Geometry](../volumes/F18-o-minimality.md), [T11 Automorphic Forms](../volumes/T11-automorphic-forms.md), [T12 Galois Representations](../volumes/T12-galois-representations.md), [X15 Vertex Algebras and Moonshine](../volumes/X15-vertex-algebras-and-moonshine.md).

## Vì sao nên đọc

A modular form is a function on the upper half-plane with so much symmetry that its Fourier coefficients carry arithmetic: the number of ways to write $n$ as a sum of squares, the partition function, the point counts of elliptic curves. This volume builds the theory up to Hecke eigenforms and their L-functions, the objects of the modularity theorem.

**Cột mốc.** The theory of newforms (Atkin and Lehner): the space of cusp forms of weight $k$ on $\Gamma_0(N)$ has a basis built from Hecke eigenforms of level dividing $N$, and each newform has an L-function with an Euler product and a functional equation.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Topics in Classical Automorphic Forms](https://doi.org/10.1090/gsm/017) - Henryk Iwaniec, 1997, sách, American Mathematical Society. Modular forms from the side of analytic number theory, with Poincaré series, Kloosterman sums, theta functions and bounds for Fourier coefficients.
- [Modular Forms](https://doi.org/10.1007/3-540-29593-3) - Toshitsune Miyake, 1989, sách, Springer. Treats modular groups, Hecke operators, Eisenstein series and the theory of newforms on congruence subgroups, with the proofs written out in full.

## Các chương trong kế hoạch

1 $\mathrm{SL}_2(\mathbb{Z})$ and the upper half-plane; 2 Modular forms and Eisenstein series; 3 The valence formula and dimension formulas; 4 Congruence subgroups; 5 Modular curves as Riemann surfaces; 6 Hecke operators; 7 The Petersson inner product and newforms; 8 L-functions of modular forms and their functional equations; 9 Theta functions and sums of squares; 10 The Eichler-Shimura construction; 11 Maass forms.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Modular Forms](https://doi.org/10.1007/3-540-29593-3) - Toshitsune Miyake, 1989, sách, Springer. Treats modular groups, Hecke operators, Eisenstein series and the theory of newforms on congruence subgroups, with the proofs written out in full.
- [Topics in Classical Automorphic Forms](https://doi.org/10.1090/gsm/017) - Henryk Iwaniec, 1997, sách, American Mathematical Society. Modular forms from the side of analytic number theory, with Poincaré series, Kloosterman sums, theta functions and bounds for Fourier coefficients.
- [Hecke operators on Γ0(m)](https://doi.org/10.1007/BF01359701) - A. O. L. Atkin và J. Lehner, 1970, bài báo, Mathematische Annalen. The paper that founds the theory of newforms, the milestone of the volume.
- [The sphere packing problem in dimension 8](https://doi.org/10.4007/annals.2017.185.3.7) - Maryna Viazovska, 2017, bài báo, Annals of Mathematics. Builds a function from modular forms and quasimodular forms that proves the E8 lattice gives the densest sphere packing in dimension 8.
- [The unbounded denominators conjecture](https://doi.org/10.1090/jams/1053) - Frank Calegari, Vesselin Dimitrov và cs., 2025, bài báo, Journal of the American Mathematical Society. Proves that a modular form for a noncongruence subgroup has Fourier coefficients with unbounded denominators, by arithmetic holonomy bounds.

## Nguồn trong kế hoạch

Diamond and Shurman, A First Course in Modular Forms (2005); Serre, A Course in Arithmetic (1973); Miyake, Modular Forms (1989); Iwaniec, Topics in Classical Automorphic Forms (1997).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [The unbounded denominators conjecture](https://doi.org/10.1090/jams/1053) - Frank Calegari, Vesselin Dimitrov và cs., 2025, bài báo, Journal of the American Mathematical Society. Proves that a modular form for a noncongruence subgroup has Fourier coefficients with unbounded denominators, by arithmetic holonomy bounds.

### Nghiên cứu gần đây trong kế hoạch

Viazovska's solution of the sphere packing problem in dimension 8 (2017) and, with Cohn, Kumar, Miller and Radchenko, in dimension 24 (2017), by modular forms; the unbounded denominators conjecture (Calegari, Dimitrov and Tang, 2021); the formalization of Fermat's Last Theorem in Lean, a project led by Buzzard since 2024, which needs this theory; modularity of elliptic curves over real quadratic fields (T12).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/NumberTheory/ModularForms` (`SlashActions.lean`, `CongruenceSubgroups.lean`, `EisensteinSeries`, `LevelOne`, `QExpansion.lean`, `JacobiTheta`, `DedekindEta.lean`, `Petersson.lean`, `LFunction.lean`, `DimensionFormulas`), `Mathlib/NumberTheory/HeckeRing`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
