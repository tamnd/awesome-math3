# T17 Automorphic L-Functions

Trang này bằng tiếng Anh: [English](../../volumes/T17-automorphic-l-functions.md).

[Awesome Math 3.0](../README.md) / [Lý thuyết số](../shelves/T-number-theory.md) / T17

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [T11 Automorphic Forms](../volumes/T11-automorphic-forms.md).

## Vì sao nên đọc

Every automorphic representation has an L-function, and almost every open problem of the Langlands program is a statement about one: its analytic continuation, its size on the critical line, the location of its zeros. This volume builds the methods that construct these L-functions and the methods that bound them, from Rankin-Selberg to the subconvexity bounds of the last fifteen years.

**Cột mốc.** The subconvexity theorem of Michel and Venkatesh (2010): the L-functions of automorphic representations of $\mathrm{GL}_2$ and of $\mathrm{GL}_2 \times \mathrm{GL}_2$ over a number field satisfy a bound strictly below the convexity bound, uniformly in all aspects.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Automorphic Representations and L-Functions for the General Linear Group](https://doi.org/10.1017/CBO9780511973628) - Dorian Goldfeld và Joseph Hundley, 2011, sách, Cambridge University Press. A graduate text that builds automorphic representations of the general linear group over the adeles, starting from GL(1), and their L-functions.
- [Eisenstein Series and Automorphic L-Functions](https://doi.org/10.1090/coll/058) - Freydoon Shahidi, 2010, sách, American Mathematical Society. The Langlands-Shahidi method, which gets the analytic properties of automorphic L-functions from the constant terms of Eisenstein series.
- [Lectures on Automorphic L-functions](https://doi.org/10.1090/fim/020) - James W. Cogdell, Henry H. Kim và cs., 2009, sách, American Mathematical Society. Three sets of lectures on L-functions of GL(n), on the Langlands-Shahidi method and on the analytic use of automorphic L-functions.

## Các chương trong kế hoạch

1 L-functions of automorphic representations: what is expected; 2 Rankin-Selberg integrals for $\mathrm{GL}_n \times \mathrm{GL}_m$; 3 The Langlands-Shahidi method; 4 Converse theorems of Cogdell and Piatetski-Shapiro; 5 Functoriality: symmetric square, cube and fourth power; 6 Bounds toward the Ramanujan conjecture; 7 The convexity bound and the subconvexity problem; 8 Amplification and moments; 9 Subconvexity for $\mathrm{GL}_2$ by periods; 10 Subconvexity for $\mathrm{GL}_3$ and $\mathrm{GL}_n$; 11 Symmetric power functoriality for modular forms; 12 Quantum unique ergodicity and open problems.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Lectures on Automorphic L-functions](https://doi.org/10.1090/fim/020) - James W. Cogdell, Henry H. Kim và cs., 2009, sách, American Mathematical Society. Three sets of lectures on L-functions of GL(n), on the Langlands-Shahidi method and on the analytic use of automorphic L-functions.
- [Eisenstein Series and Automorphic L-Functions](https://doi.org/10.1090/coll/058) - Freydoon Shahidi, 2010, sách, American Mathematical Society. The Langlands-Shahidi method, which gets the analytic properties of automorphic L-functions from the constant terms of Eisenstein series.
- [Automorphic Representations and L-Functions for the General Linear Group](https://doi.org/10.1017/CBO9780511973628) - Dorian Goldfeld và Joseph Hundley, 2011, sách, Cambridge University Press. A graduate text that builds automorphic representations of the general linear group over the adeles, starting from GL(1), and their L-functions.
- [Mass equidistribution for Hecke eigenforms](https://doi.org/10.4007/annals.2010.172.1517) - Roman Holowinsky và Kannan Soundararajan, 2010, bài báo, Annals of Mathematics. Proves quantum unique ergodicity for holomorphic Hecke eigenforms by two methods that cover each other's failures.
- [The subconvexity problem for GL2](https://doi.org/10.1007/s10240-010-0025-8) - Philippe Michel và Akshay Venkatesh, 2010, bài báo, Publications Mathématiques de l'IHÉS. The subconvexity bound for L-functions of GL(2) over any number field, uniform in all aspects, which is the milestone of the volume.
- [Symmetric power functoriality for holomorphic modular forms](https://doi.org/10.1007/s10240-021-00127-3) - James Newton và Jack A. Thorne, 2021, bài báo, Publications Mathématiques de l'IHÉS. Proves that each symmetric power of a level one holomorphic newform is automorphic.

## Nguồn trong kế hoạch

Iwaniec and Kowalski, Analytic Number Theory (2004); Cogdell, Kim and Murty, Lectures on Automorphic L-functions (2004); Shahidi, Eisenstein Series and Automorphic L-Functions (2010).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Symmetric power functoriality for holomorphic modular forms](https://doi.org/10.1007/s10240-021-00127-3) - James Newton và Jack A. Thorne, 2021, bài báo, Publications Mathématiques de l'IHÉS. Proves that each symmetric power of a level one holomorphic newform is automorphic.

### Nghiên cứu gần đây trong kế hoạch

Subconvexity for $\mathrm{GL}_2$ over number fields (Michel and Venkatesh, 2010); quantum unique ergodicity for holomorphic Hecke eigenforms (Holowinsky and Soundararajan, 2010); subconvexity for $\mathrm{GL}_3$ by the delta method (Munshi) and for standard L-functions of $\mathrm{GL}_n$ in the spectral aspect (Nelson); symmetric power functoriality for holomorphic modular forms (Newton and Thorne, 2021); the bound 7/64 toward Ramanujan (Kim and Sarnak), still the best for $\mathrm{GL}_2$ over $\mathbb{Q}$; functoriality beyond endoscopy, open.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support: `Mathlib/NumberTheory/LSeries`, `Mathlib/NumberTheory/ModularForms/LFunction.lean`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
