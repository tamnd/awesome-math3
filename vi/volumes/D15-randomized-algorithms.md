# D15 Randomized Algorithms

Trang này bằng tiếng Anh: [English](../../volumes/D15-randomized-algorithms.md).

[Awesome Math 3.0](../README.md) / [Toán rời rạc](../shelves/D-discrete-mathematics.md) / D15

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [D4 Phương pháp xác suất](../volumes/D4-probabilistic-method.md), [D12 Thuật toán](../volumes/D12-algorithms.md), [P4 Quá trình ngẫu nhiên](../volumes/P4-stochastic-processes.md).

Đọc tiếp: [D20 Linear Extensions and Order Dimension](../volumes/D20-linear-extensions-and-dimension.md), [D26 Fine-Grained Complexity](../volumes/D26-fine-grained-complexity.md).

## Vì sao nên đọc

Coin flips make many algorithms simpler and faster: hashing, sketching, testing identities, sampling. This volume teaches the probabilistic analysis of such algorithms and leads you to a problem where randomness is the only known road to an efficient answer: approximating the permanent.

**Cột mốc.** The fully polynomial randomized approximation scheme for the permanent of a nonnegative matrix (Jerrum, Sinclair and Vigoda, 2004), built on the equivalence of approximate counting and sampling and on canonical paths for a Markov chain on matchings.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Probability and Computing: Randomized Algorithms and Probabilistic Analysis](https://doi.org/10.1017/cbo9780511813603) - Michael Mitzenmacher và Eli Upfal, 2005, sách, Cambridge University Press. A first text on probability for computer science, with Chernoff bounds, balls and bins, the probabilistic method, Markov chains, coupling and martingales, with exercises.
- [Counting, Sampling and Integrating: Algorithms and Complexity](https://doi.org/10.1007/978-3-0348-8005-3) - Mark Jerrum, 2003, sách, Birkhäuser. Short lectures on approximate counting by Markov chains, with canonical paths, coupling, matchings, the volume of convex bodies and the hardness of counting.
- [Randomized Algorithms](https://doi.org/10.1017/cbo9780511814075) - Rajeev Motwani và Prabhakar Raghavan, 1995, sách, Cambridge University Press. A graduate text on randomized algorithms, with game tree evaluation, tail bounds, the probabilistic method, Markov chains, hashing, number theoretic and parallel algorithms.

## Các chương trong kế hoạch

1 Las Vegas and Monte Carlo: minimum cuts by contraction; 2 Balls into bins and the power of two choices; 3 Hashing: universal, perfect and cuckoo hashing; 4 Fingerprints and polynomial identity testing; 5 Random walks on graphs: hitting times, cover times and electrical networks; 6 Streaming and sketching; 7 Dimension reduction and nearest neighbour search; 8 The algorithmic local lemma (Moser and Tardos, 2010); 9 Markov chain Monte Carlo: the Metropolis rule and Glauber dynamics, with the coupling and conductance bounds of P4; 10 Approximate counting and its equivalence with sampling; 11 Canonical paths and the matching chain; 12 Approximating the permanent.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Randomized Algorithms](https://doi.org/10.1017/cbo9780511814075) - Rajeev Motwani và Prabhakar Raghavan, 1995, sách, Cambridge University Press. A graduate text on randomized algorithms, with game tree evaluation, tail bounds, the probabilistic method, Markov chains, hashing, number theoretic and parallel algorithms.
- [Counting, Sampling and Integrating: Algorithms and Complexity](https://doi.org/10.1007/978-3-0348-8005-3) - Mark Jerrum, 2003, sách, Birkhäuser. Short lectures on approximate counting by Markov chains, with canonical paths, coupling, matchings, the volume of convex bodies and the hardness of counting.
- [Probability and Computing: Randomized Algorithms and Probabilistic Analysis](https://doi.org/10.1017/cbo9780511813603) - Michael Mitzenmacher và Eli Upfal, 2005, sách, Cambridge University Press. A first text on probability for computer science, with Chernoff bounds, balls and bins, the probabilistic method, Markov chains, coupling and martingales, with exercises.
- [Spectral Independence in High-Dimensional Expanders and Applications to the Hardcore Model](https://arxiv.org/abs/2001.00303) - Nima Anari, Kuikui Liu và cs., 2020, bài báo hội nghị (miễn phí), 2020 IEEE 61st Annual Symposium on Foundations of Computer Science (FOCS). [doi](https://doi.org/10.1109/focs46700.2020.00125). The paper that defines spectral independence and uses local spectral expanders to prove fast mixing of Glauber dynamics for the hardcore model up to the uniqueness threshold.
- [Computational transition at the uniqueness threshold](https://doi.org/10.1109/focs.2010.34) - Allan Sly, 2010, bài báo hội nghị, 2010 IEEE 51st Annual Symposium on Foundations of Computer Science. Proves that approximate counting of independent sets in the hardcore model is hard past the uniqueness threshold, unless NP equals RP.
- [Log-concave polynomials II: High-dimensional walks and an FPRAS for counting bases of a matroid](https://doi.org/10.4007/annals.2024.199.1.4) - Nima Anari, Kuikui Liu và cs., 2024, bài báo, Annals of Mathematics. Proves that the bases-exchange walk of a matroid mixes fast, with log-concave polynomials, and so gives a randomized approximation scheme for the number of bases.

## Nguồn trong kế hoạch

Motwani and Raghavan, Randomized Algorithms (1995); Mitzenmacher and Upfal, Probability and Computing (2nd ed., 2017); Jerrum, Counting, Sampling and Integrating: Algorithms and Complexity (2003).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Kuikui Liu** - Các tập: [D15](../volumes/D15-randomized-algorithms.md), [P14](../volumes/P14-mixing-times.md). Số công trình được trích dẫn: 2.
- **Nima Anari** - Các tập: [D15](../volumes/D15-randomized-algorithms.md), [P14](../volumes/P14-mixing-times.md). Số công trình được trích dẫn: 2.
- **Shayan Oveis Gharan** - Các tập: [D15](../volumes/D15-randomized-algorithms.md), [P14](../volumes/P14-mixing-times.md). Số công trình được trích dẫn: 2.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Log-concave polynomials II: High-dimensional walks and an FPRAS for counting bases of a matroid](https://doi.org/10.4007/annals.2024.199.1.4) - Nima Anari, Kuikui Liu và cs., 2024, bài báo, Annals of Mathematics. Proves that the bases-exchange walk of a matroid mixes fast, with log-concave polynomials, and so gives a randomized approximation scheme for the number of bases.
- [Spectral Independence in High-Dimensional Expanders and Applications to the Hardcore Model](https://arxiv.org/abs/2001.00303) - Nima Anari, Kuikui Liu và cs., 2020, bài báo hội nghị (miễn phí), 2020 IEEE 61st Annual Symposium on Foundations of Computer Science (FOCS). [doi](https://doi.org/10.1109/focs46700.2020.00125). The paper that defines spectral independence and uses local spectral expanders to prove fast mixing of Glauber dynamics for the hardcore model up to the uniqueness threshold.

### Nghiên cứu gần đây trong kế hoạch

Moser and Tardos (2010) made the local lemma algorithmic. Anari, Liu and Oveis Gharan (2020) introduced spectral independence, which gave fast mixing of Glauber dynamics for the hardcore model up to the uniqueness threshold; Sly (2010) had shown that approximate counting is hard beyond it. Anari, Liu, Oveis Gharan and Vinzant (2019) proved the Mihail-Vazirani conjecture on the bases-exchange walk and counted bases of matroids approximately. Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva (2022) computed maximum flows in almost-linear time. Derandomizing polynomial identity testing is open.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Probability/ProbabilityMassFunction` (the monad of finite distributions, a base for randomized programs), `Mathlib/LinearAlgebra/Matrix/Permanent.lean`; the analysis of randomized algorithms has little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
