# F17 Descriptive Set Theory and Borel Combinatorics

Trang này bằng tiếng Anh: [English](../../volumes/F17-borel-combinatorics.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F17

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [F9 Phương pháp forcing](../volumes/F9-forcing.md), [D3 Lý thuyết đồ thị](../volumes/D3-graph-theory.md), [N16 Lý thuyết ergodic](../volumes/N16-ergodic-theory.md).

## Vì sao nên đọc

A theorem of finite combinatorics often fails when you ask for a solution that is Borel or measurable: the Banach-Tarski paradox is the old example. Borel combinatorics asks which theorems of graph theory survive, with answers from determinacy, from ergodic theory and, since 2020, from distributed algorithms.

**Cột mốc.** Marks's theorem (2016): for each $d \geq 3$ there is a $d$-regular acyclic Borel graph with Borel chromatic number $d + 1$, so the Borel form of Brooks's theorem fails.

## Các chương trong kế hoạch

1 Polish spaces and the Borel hierarchy; 2 Analytic sets and the separation theorems; 3 Baire category and measure on Polish spaces; 4 Borel determinacy and its uses; 5 Borel graphs and Borel chromatic numbers; 6 Marks's determinacy method; 7 Borel matchings and the Borel circle squaring; 8 Measurable combinatorics and the Lovász local lemma; 9 Distributed algorithms and descriptive combinatorics; 10 Countable Borel equivalence relations and hyperfiniteness; 11 Orbit equivalence and cost; 12 Open problems: Weiss's question and Martin's conjecture.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Borel combinatorics of locally finite graphs](https://doi.org/10.1017/9781009036214.008) - Oleg Pikhurko, 2021, chương sách (miễn phí), Surveys in Combinatorics 2021. A survey of Borel, measurable and Baire measurable colorings, matchings and equidecompositions of locally finite graphs, free on arXiv.
- [A determinacy approach to Borel combinatorics](https://doi.org/10.1090/jams/836) - Andrew Marks, 2016, bài báo, Journal of the American Mathematical Society. Uses Borel determinacy to show that some Borel graphs have no Borel colorings or matchings that exist in the plain sense.
- [Borel circle squaring](https://doi.org/10.4007/annals.2017.186.2.4) - Andrew S. Marks và Spencer T. Unger, 2017, bài báo, Annals of Mathematics. Proves that a disk and a square of the same area can be cut into finitely many Borel pieces that are translated to one another.
- [Descriptive Graph Combinatorics](https://math.berkeley.edu/~marks/papers/combinatorics20book.pdf) - Alexander S. Kechris và Andrew S. Marks, 2020, bản thảo (miễn phí). A free survey of Borel and measurable colorings, matchings and paradoxical decompositions of definable graphs, with open problems.

## Nguồn trong kế hoạch

Kechris, Classical Descriptive Set Theory (1995); Kechris and Marks, Descriptive Graph Combinatorics (survey); Pikhurko, Borel Combinatorics of Locally Finite Graphs (survey, 2021).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Andrew S. Marks** - Các tập: [F17](../volumes/F17-borel-combinatorics.md). Số công trình được trích dẫn: 2.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Borel combinatorics of locally finite graphs](https://doi.org/10.1017/9781009036214.008) - Oleg Pikhurko, 2021, chương sách (miễn phí), Surveys in Combinatorics 2021. A survey of Borel, measurable and Baire measurable colorings, matchings and equidecompositions of locally finite graphs, free on arXiv.
- [Descriptive Graph Combinatorics](https://math.berkeley.edu/~marks/papers/combinatorics20book.pdf) - Alexander S. Kechris và Andrew S. Marks, 2020, bản thảo (miễn phí). A free survey of Borel and measurable colorings, matchings and paradoxical decompositions of definable graphs, with open problems.

### Nghiên cứu gần đây trong kế hoạch

Marks's determinacy approach to Borel combinatorics (2016); the Borel circle squaring of Marks and Unger (2017) and the measurable one of Grabowski, Máthé and Pikhurko (2017); Bernshteyn's bridge between the LOCAL model of distributed computing and descriptive combinatorics; the proof that Borel actions of groups of polynomial growth give hyperfinite equivalence relations, through Borel asymptotic dimension (Conley, Jackson, Marks, Seward and Tucker-Drob); Weiss's question whether every Borel action of a countable amenable group is hyperfinite, open; Martin's conjecture on Turing invariant functions, open, with partial results since 2020.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Topology/MetricSpace/Polish.lean`, `Mathlib/MeasureTheory/Constructions/Polish` (the Lusin-Souslin theorem), `Mathlib/Topology/Baire`, `Mathlib/SetTheory/Descriptive/Tree.lean`, `Mathlib/Combinatorics/SimpleGraph`. Borel determinacy and Borel chromatic numbers are new work.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
