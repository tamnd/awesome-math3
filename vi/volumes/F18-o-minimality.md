# F18 O-Minimality and Diophantine Geometry

Trang này bằng tiếng Anh: [English](../../volumes/F18-o-minimality.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F18

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [F8 Lý thuyết mô hình](../volumes/F8-model-theory.md), [G7 Đa tạp đại số](../volumes/G7-algebraic-varieties.md), [T7 Modular Forms](../volumes/T7-modular-forms.md).

## Vì sao nên đọc

A definable set in an o-minimal structure has few rational points unless it contains an algebraic piece; this counting theorem of Pila and Wilkie became the main tool for problems of unlikely intersections in number theory. You see logic prove the André-Oort conjecture and the algebraicity of Hodge loci.

**Cột mốc.** The Pila-Wilkie counting theorem, and its use in Pila's proof (2011) of the André-Oort conjecture for products of modular curves.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Point-Counting and the Zilber-Pink Conjecture](https://doi.org/10.1017/9781009170314) - Jonathan Pila, 2022, sách, Cambridge University Press. Proves the Pila-Wilkie counting theorem for rational points on definable sets and uses it for the Manin-Mumford and André-Oort conjectures and for the conditional cases of Zilber-Pink.
- [Some Problems of Unlikely Intersections in Arithmetic and Geometry](https://doi.org/10.1515/9781400842711) - Umberto Zannier, 2012, sách, Princeton University Press. Lecture notes on unlikely intersections in tori, abelian varieties and Shimura varieties, with the point-counting method of Pila and Zannier and appendixes by David Masser.
- [Tame Topology and O-minimal Structures](https://doi.org/10.1017/CBO9780511525919) - Lou van den Dries, 1998, sách, Cambridge University Press. A book on o-minimal structures, with cell decomposition, dimension and Euler characteristic, and triangulation of definable sets.

## Các chương trong kế hoạch

1 O-minimal structures and cell decomposition; 2 Wilkie's theorem: the real exponential field is o-minimal; 3 Restricted analytic functions and the structure $\mathbb{R}_{\mathrm{an},\exp}$; 4 The Pila-Wilkie counting theorem; 5 The Pila-Zannier strategy and the Manin-Mumford conjecture; 6 Special points on modular curves and André-Oort for $\mathbb{C}^n$; 7 Shimura varieties and definable fundamental domains; 8 André-Oort for $\mathcal{A}_g$ and for all Shimura varieties; 9 Functional transcendence: the Ax-Schanuel theorem; 10 O-minimal GAGA and the algebraicity of Hodge loci; 11 Effective counting and complex cellular structures; 12 The Zilber-Pink conjecture: what is proved and what is claimed.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Tame Topology and O-minimal Structures](https://doi.org/10.1017/CBO9780511525919) - Lou van den Dries, 1998, sách, Cambridge University Press. A book on o-minimal structures, with cell decomposition, dimension and Euler characteristic, and triangulation of definable sets.
- [Some Problems of Unlikely Intersections in Arithmetic and Geometry](https://doi.org/10.1515/9781400842711) - Umberto Zannier, 2012, sách, Princeton University Press. Lecture notes on unlikely intersections in tori, abelian varieties and Shimura varieties, with the point-counting method of Pila and Zannier and appendixes by David Masser.
- [Point-Counting and the Zilber-Pink Conjecture](https://doi.org/10.1017/9781009170314) - Jonathan Pila, 2022, sách, Cambridge University Press. Proves the Pila-Wilkie counting theorem for rational points on definable sets and uses it for the Manin-Mumford and André-Oort conjectures and for the conditional cases of Zilber-Pink.

## Nguồn trong kế hoạch

van den Dries, Tame Topology and O-minimal Structures (1998); Pila, Point-Counting and the Zilber-Pink Conjecture (2022); Zannier, Some Problems of Unlikely Intersections in Arithmetic and Geometry (2012).

### Nghiên cứu gần đây trong kế hoạch

Pila's proof of André-Oort for $\mathbb{C}^n$ (2011); Tsimerman's proof of André-Oort for $\mathcal{A}_g$ (2018), with the averaged Colmez formula of Andreatta, Goren, Howard and Madapusi Pera and of Yuan and Zhang; the proof of the André-Oort conjecture for all Shimura varieties by Pila, Shankar and Tsimerman, with Esnault and Groechenig (2021 preprint); the Ax-Schanuel theorem for Shimura varieties (Mok, Pila and Tsimerman, 2019); the algebraicity of Hodge loci by Bakker, Klingler and Tsimerman (2020) and o-minimal GAGA (Bakker, Brunebarbe and Tsimerman); the complex cellular structures of Binyamini and Novikov (2019) and effective Pila-Wilkie bounds. As of December 2026 no refereed proof is known of the Zilber-Pink conjecture. Preprints of OpenAI claim it for abelian varieties (September 2026) and for complex mixed Shimura varieties (December 2026).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/ModelTheory` (`Order.lean`, `Definability.lean`), `Mathlib/Analysis/Complex/UpperHalfPlane`, `Mathlib/NumberTheory/ModularForms`. O-minimality is not in Mathlib; the main theorems are stated with a written reason.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
