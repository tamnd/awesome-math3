# D18 Random Graphs

Trang này bằng tiếng Anh: [English](../../volumes/D18-random-graphs.md).

[Awesome Math 3.0](../README.md) / [Toán rời rạc](../shelves/D-discrete-mathematics.md) / D18

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [D7 Tổ hợp cực trị](../volumes/D7-extremal-combinatorics.md), [P4 Quá trình ngẫu nhiên](../volumes/P4-stochastic-processes.md).

## Vì sao nên đọc

A random graph is the simplest model of a large network, and it shows sharp phase transitions: a giant component, connectivity and Hamilton cycles all appear suddenly. This volume takes you from the classical thresholds to the questions of statistics and computing on random structures: when can you find hidden communities, and when does a random formula stop being satisfiable?

**Cột mốc.** The Kesten-Stigum threshold for the stochastic block model with two communities (Mossel, Neeman and Sly; Massoulié): the communities can be detected better than chance if and only if (a - b)^2 > 2(a + b).

## Các chương trong kế hoạch

1 G(n, p), G(n, m) and thresholds revisited; 2 Small subgraphs and Poisson approximation; 3 The giant component and branching processes; 4 Connectivity, hitting times and perfect matchings; 5 Hamilton cycles and Pósa rotations; 6 Spread measures and spanning structures at the expectation threshold; 7 The chromatic number of G(n, 1/2): concentration and non-concentration; 8 Random regular graphs and the configuration model; 9 Sharp thresholds and random k-SAT; 10 The cavity method and the satisfiability threshold for large k; 11 Belief propagation on trees and the reconstruction problem; 12 The stochastic block model and the Kesten-Stigum threshold.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Community detection thresholds and the weak Ramanujan property](https://doi.org/10.1145/2591796.2591857) - Laurent Massoulié, 2014, bài báo hội nghị (miễn phí), Proceedings of the Forty-Sixth Annual ACM Symposium on Theory of Computing (STOC 2014). An independent proof of detection above the Kesten-Stigum threshold, by the spectrum of a matrix that counts self-avoiding paths in the graph.
- [Community Detection and Stochastic Block Models](https://doi.org/10.1561/0100000067) - Emmanuel Abbe, 2018, bài báo (miễn phí), Foundations and Trends in Communications and Information Theory. A monograph on the stochastic block model that covers exact recovery, weak recovery at the Kesten-Stigum threshold, partial recovery and the gaps between statistical and computational limits.
- [A Proof of the Block Model Threshold Conjecture](https://doi.org/10.1007/s00493-016-3238-8) - Elchanan Mossel, Joe Neeman và cs., 2018, bài báo (miễn phí), Combinatorica. Gives an efficient algorithm that detects the two communities of the sparse block model above the Kesten-Stigum threshold, which is the positive half of the milestone of the volume.
- [A new proof of Friedman's second eigenvalue theorem and its extension to random lifts](https://doi.org/10.24033/asens.2450) - Charles Bordenave, 2020, bài báo (miễn phí), Annales scientifiques de l'École normale supérieure. A new proof of Friedman's theorem that random regular graphs are almost Ramanujan, with an extension to random lifts of graphs.
- [Non-concentration of the chromatic number of a random graph](https://doi.org/10.1090/jams/957) - Annika Heckel, 2021, bài báo (miễn phí), Journal of the American Mathematical Society. Shows that the chromatic number of G(n, 1/2) is not concentrated on fewer than n^(1/4 - epsilon) consecutive values for infinitely many n, which addresses a long-standing question of Erdős.
- [Proof of the satisfiability conjecture for large k](https://doi.org/10.4007/annals.2022.196.1.1) - Jian Ding, Allan Sly và cs., 2022, bài báo (miễn phí), Annals of Mathematics. Proves that random k-SAT has a sharp satisfiability threshold for all large k, at the value that the one-step replica symmetry breaking heuristic of statistical physics predicts.

## Nguồn trong kế hoạch

Janson, Łuczak and Ruciński, Random Graphs (2000); Frieze and Karoński, Introduction to Random Graphs (2016); Abbe, Community detection and stochastic block models (Found. Trends Commun. Inf. Theory, 2018).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Allan Sly** - Các tập: [D15](../volumes/D15-randomized-algorithms.md), [D18](../volumes/D18-random-graphs.md), [P14](../volumes/P14-mixing-times.md). Số công trình được trích dẫn: 4.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Proof of the satisfiability conjecture for large k](https://doi.org/10.4007/annals.2022.196.1.1) - Jian Ding, Allan Sly và cs., 2022, bài báo (miễn phí), Annals of Mathematics. Proves that random k-SAT has a sharp satisfiability threshold for all large k, at the value that the one-step replica symmetry breaking heuristic of statistical physics predicts.
- [Non-concentration of the chromatic number of a random graph](https://doi.org/10.1090/jams/957) - Annika Heckel, 2021, bài báo (miễn phí), Journal of the American Mathematical Society. Shows that the chromatic number of G(n, 1/2) is not concentrated on fewer than n^(1/4 - epsilon) consecutive values for infinitely many n, which addresses a long-standing question of Erdős.
- [A new proof of Friedman's second eigenvalue theorem and its extension to random lifts](https://doi.org/10.24033/asens.2450) - Charles Bordenave, 2020, bài báo (miễn phí), Annales scientifiques de l'École normale supérieure. A new proof of Friedman's theorem that random regular graphs are almost Ramanujan, with an extension to random lifts of graphs.

### Nghiên cứu gần đây trong kế hoạch

Frankston, Kahn, Narayanan and Park (2021) proved the fractional expectation threshold conjecture, and Park and Pham (2022) proved the Kahn-Kalai conjecture and Talagrand's selector process conjecture. Ding, Sly and Sun (2015) determined the satisfiability threshold of random k-SAT for large k. Heckel (2021) proved that, for some n, the chromatic number of G(n, 1/2) is not concentrated on fewer than n^(1/4 - epsilon) values, and Heckel and Riordan raised this to n^(1/2 - epsilon). The detection threshold of the stochastic block model was settled between 2014 and 2018 by Mossel, Neeman and Sly and by Massoulié, and the case of more communities led to computational and statistical gaps. Bordenave (2020) gave a new proof of Friedman's theorem that random regular graphs are almost Ramanujan.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Probability/Combinatorics/BinomialRandomGraph` (the definition only); little support beyond it.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
