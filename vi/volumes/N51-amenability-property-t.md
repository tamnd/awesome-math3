# N51 Amenability and Property (T)

Trang này bằng tiếng Anh: [English](../../volumes/N51-amenability-property-t.md).

[Awesome Math 3.0](../README.md) / [Giải tích](../shelves/N-analysis.md) / N51

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 350 trang.

## Trước và sau

Đọc trước: [N26 Abstract Harmonic Analysis](../volumes/N26-abstract-harmonic-analysis.md).

## Vì sao nên đọc

Amenable groups admit invariant means; groups with property (T) are as far from amenable as possible. Between them lie the Haagerup property and weak amenability. These properties decide questions in operator algebras, ergodic theory and expander graphs, and since 2016 computers have proved property (T) for groups where human methods failed.

**Cột mốc.** Property (T) for Aut(F_n), n ≥ 5, proved by Kaluba, Nowak and Ozawa for n = 5 and by Kaluba, Kielak and Nowak for n ≥ 6 with Ozawa's semidefinite criterion.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Amenability of Discrete Groups by Examples](https://doi.org/10.1090/surv/266) - Kate Juschenko, 2022, sách, American Mathematical Society. Teaches amenability through examples, from paradoxical decompositions and Følner sets to elementary amenable groups, groups of interval exchanges and a criterion of amenability through actions.
- [C*-Algebras and Finite-Dimensional Approximations](https://doi.org/10.1090/gsm/088) - Nathanial P. Brown và Narutaka Ozawa, 2008, sách, American Mathematical Society. Treats nuclear and exact C*-algebras, amenable groups and their group algebras, and quasidiagonality, with the approximation methods that the recent work on classification uses.

## Các chương trong kế hoạch

1 Amenable groups: Følner sets, invariant means and paradoxical decompositions; 2 Amenable actions and exactness; 3 Property (T): definitions and examples; 4 Expanders from property (T); 5 The Haagerup property; 6 Weak amenability and the Cowling-Haagerup constant; 7 Approximation properties of group von Neumann algebras; 8 Strong property (T); 9 Ozawa's semidefinite criterion; 10 Property (T) for Aut(F_n); 11 Topological full groups: the theorem of Juschenko and Monod; 12 Monod's piecewise projective groups; 13 Thompson's group F and sofic groups: what is proved and what is claimed.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [C*-Algebras and Finite-Dimensional Approximations](https://doi.org/10.1090/gsm/088) - Nathanial P. Brown và Narutaka Ozawa, 2008, sách, American Mathematical Society. Treats nuclear and exact C*-algebras, amenable groups and their group algebras, and quasidiagonality, with the approximation methods that the recent work on classification uses.
- [Amenability of Discrete Groups by Examples](https://doi.org/10.1090/surv/266) - Kate Juschenko, 2022, sách, American Mathematical Society. Teaches amenability through examples, from paradoxical decompositions and Følner sets to elementary amenable groups, groups of interval exchanges and a criterion of amenability through actions.
- [Cantor systems, piecewise translations and simple amenable groups](https://arxiv.org/abs/1204.2132) - Kate Juschenko và Nicolas Monod, 2013, bài báo (miễn phí), Annals of Mathematics. [doi](https://doi.org/10.4007/annals.2013.178.2.7). Gives the first finitely generated infinite simple amenable groups, through invariant states for piecewise translations of the integers.

## Nguồn trong kế hoạch

Juschenko, *Amenability of Discrete Groups by Examples* (2022); Bekka, de la Harpe and Valette, *Kazhdan's Property (T)* (2008); Brown and Ozawa, *C*-Algebras and Finite-Dimensional Approximations* (2008).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Kate Juschenko** - Các tập: [N51](../volumes/N51-amenability-property-t.md), [G17](../volumes/G17-geometric-group-theory.md). Số công trình được trích dẫn: 3.

### Nghiên cứu gần đây trong kế hoạch

Lafforgue (2008): strong property (T) for SL(3,ℝ). Lafforgue and de la Salle (2011): noncommutative L^p spaces without the approximation property. Haagerup and de Laat (2013): simple Lie groups without the approximation property. Juschenko and Monod (Annals of Mathematics, 2013): simple finitely generated infinite amenable groups. Monod (2013): nonamenable groups of piecewise projective homeomorphisms without free subgroups. Ozawa (2016): the semidefinite characterization of property (T). Kaluba, Nowak and Ozawa (2019): Aut(F_5) has property (T). Kaluba, Kielak and Nowak (Annals of Mathematics, 2021): Aut(F_n) has property (T) for n ≥ 6. As of December 2026 no refereed proof settles whether Thompson's group F is amenable or whether all groups are sofic. Preprints of OpenAI of September 2026 claim that F is not amenable (`openai2026thompson`) and that a nonsofic group exists.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/MeasureTheory/Group/FoelnerFilter.lean`; little support for amenability and property (T).

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
