# D10 Structural Graph Theory

Trang này bằng tiếng Anh: [English](../../volumes/D10-structural-graph-theory.md).

[Awesome Math 3.0](../README.md) / [Toán rời rạc](../shelves/D-discrete-mathematics.md) / D10

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [D7 Tổ hợp cực trị](../volumes/D7-extremal-combinatorics.md), [G5 Tôpô đại số](../volumes/G5-algebraic-topology.md).

## Vì sao nên đọc

Which graphs are excluded is a strong hint about what a graph looks like. This volume follows the two great structure programs, for induced subgraphs (perfect graphs, chi-boundedness, Erdős-Hajnal) and for minors (treewidth, surfaces, the structure theorem), to the point where you can read the papers of 2020 to 2026.

**Cột mốc.** The Robertson-Seymour theorem: finite graphs are well-quasi-ordered by the minor relation, so every minor-closed class is defined by finitely many excluded minors; the structure of the proof is given from the graph minor structure theorem.

## Các chương trong kế hoạch

1 Perfect graphs and the weak perfect graph theorem; 2 The strong perfect graph theorem, in outline; 3 Chi-boundedness; 4 The Erdős-Hajnal conjecture; 5 Tree decompositions and treewidth; 6 Brambles and the excluded grid theorem; 7 Graphs on surfaces; 8 The graph minor structure theorem; 9 Hadwiger's conjecture and the bounds on it; 10 Algorithms from structure: Courcelle's theorem, twin-width and minor testing; 11 Well-quasi-ordering and the Robertson-Seymour theorem.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Polynomial bounds for the grid-minor theorem](https://doi.org/10.1145/2820609) - Chandra Chekuri và Julia Chuzhoy, 2016, bài báo, Journal of the ACM. Proves that a graph of treewidth k has a grid minor of size polynomial in k, which improves the exponential bound of Robertson and Seymour.
- [Planar graphs have bounded queue-number](https://doi.org/10.1145/3385731) - Vida Dujmović, Gwenaël Joret và cs., 2020, bài báo, Journal of the ACM. Proves the product structure theorem, that every planar graph is a subgraph of a strong product of a graph of bounded treewidth and a path, and uses it to bound the queue-number.
- [A survey of chi-boundedness](https://doi.org/10.1002/jgt.22601) - Alex Scott và Paul Seymour, 2020, bài báo, Journal of Graph Theory. A survey of the graph classes whose chromatic number is bounded by a function of the clique number, and of the open problems on them.
- [Twin-width I: Tractable FO model checking](https://doi.org/10.1145/3486655) - Édouard Bonnet, Eun Jung Kim và cs., 2022, bài báo, Journal of the ACM. Introduces twin-width and shows that first-order properties can be tested in linear time on graphs of bounded twin-width given a contraction sequence.
- [Reducing linear Hadwiger's conjecture to coloring small graphs](https://arxiv.org/abs/2108.01633) - Michelle Delcourt và Luke Postle, 2021, bản thảo (miễn phí). Proves that graphs with no K_t minor are colorable with O(t log log t) colors, and reduces the linear form of Hadwiger's conjecture to small graphs.

## Nguồn trong kế hoạch

Diestel, Graph Theory (5th ed., 2017), chapters 7 and 12; Scott and Seymour, A survey of chi-boundedness (J. Graph Theory, 2020); Robertson and Seymour, Graph Minors I to XXIII (J. Combin. Theory Ser. B, 1983 to 2012).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Twin-width I: Tractable FO model checking](https://doi.org/10.1145/3486655) - Édouard Bonnet, Eun Jung Kim và cs., 2022, bài báo, Journal of the ACM. Introduces twin-width and shows that first-order properties can be tested in linear time on graphs of bounded twin-width given a contraction sequence.
- [Reducing linear Hadwiger's conjecture to coloring small graphs](https://arxiv.org/abs/2108.01633) - Michelle Delcourt và Luke Postle, 2021, bản thảo (miễn phí). Proves that graphs with no K_t minor are colorable with O(t log log t) colors, and reduces the linear form of Hadwiger's conjecture to small graphs.
- [Planar graphs have bounded queue-number](https://doi.org/10.1145/3385731) - Vida Dujmović, Gwenaël Joret và cs., 2020, bài báo, Journal of the ACM. Proves the product structure theorem, that every planar graph is a subgraph of a strong product of a graph of bounded treewidth and a path, and uses it to bound the queue-number.
- [A survey of chi-boundedness](https://doi.org/10.1002/jgt.22601) - Alex Scott và Paul Seymour, 2020, bài báo, Journal of Graph Theory. A survey of the graph classes whose chromatic number is bounded by a function of the clique number, and of the open problems on them.

### Nghiên cứu gần đây trong kế hoạch

Chekuri and Chuzhoy (2016) proved the excluded grid theorem with polynomial bounds. Norin, Postle and Song (2019) broke the t sqrt(log t) barrier for Hadwiger's conjecture, and Delcourt and Postle (2021) improved the bound to O(t log log t). Bonnet, Kim, Thomassé and Watrigant (2020) introduced twin-width, which unifies many tractable classes. Dujmović, Joret, Micek, Morin, Ueckerdt and Wood (2020) proved the product structure theorem for planar graphs and solved the queue number problem with it. Nguyen, Scott and Seymour proved the Erdős-Hajnal conjecture for graphs with no induced five-vertex path (2023). Briański, Davies and Walczak (2023) found chi-bounded classes that are not polynomially chi-bounded. An almost-linear-time algorithm for minor testing appeared in 2024. The Erdős-Hajnal conjecture is open. As of December 2026 no refereed proof settles Hadwiger's conjecture; a preprint of OpenAI of September 2026 claims counterexamples.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support: `Mathlib/Combinatorics/SimpleGraph` has colourings, cliques and subgraphs but no minors or tree decompositions.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
