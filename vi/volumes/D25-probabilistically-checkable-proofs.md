# D25 Probabilistically Checkable Proofs

Trang này bằng tiếng Anh: [English](../../volumes/D25-probabilistically-checkable-proofs.md).

[Awesome Math 3.0](../README.md) / [Toán rời rạc](../shelves/D-discrete-mathematics.md) / D25

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [D9 Hàm Boole](../volumes/D9-boolean-functions.md), [D16 Pseudorandomness](../volumes/D16-pseudorandomness.md).

## Vì sao nên đọc

A proof can be written so that a verifier who reads three random bits of it catches any error with good probability. This fact, the PCP theorem, explains why so many optimization problems are hard to approximate. This volume builds PCPs from codes, tests and expanders and brings you to the 2-to-2 games theorem and the Unique Games Conjecture.

**Cột mốc.** The 2-to-2 games theorem (Khot, Minzer and Safra, 2018, after Dinur, Khot, Kindler and Minzer): it is NP-hard to tell a 2-to-2 game of value near 1 from one of value near 0, which is the imperfect-completeness form of the 2-to-2 conjecture, proved by expansion of the Grassmann graph.

## Các chương trong kế hoạch

1 Proofs, verifiers and constraint satisfaction; 2 Linearity testing and the Hadamard PCP; 3 Low-degree testing and the Reed-Muller PCP; 4 Composition of proofs; 5 Gap amplification; 6 Locally testable codes with constant rate, distance and locality; 7 Parallel repetition; 8 The long code and Håstad's 3-bit PCP; 9 Label cover and hardness of approximation; 10 The Unique Games Conjecture; 11 Semidefinite programs and Raghavendra's theorem; 12 The 2-to-2 games theorem.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Locally testable codes with constant rate, distance, and locality](https://doi.org/10.1145/3519935.3520024) - Irit Dinur, Shai Evra và cs., 2022, bài báo hội nghị (miễn phí), Proceedings of the 54th Annual ACM SIGACT Symposium on Theory of Computing (STOC 2022). Builds the first locally testable codes with constant rate, distance and locality, from a two-dimensional left-right Cayley complex.
- [The PCP theorem by gap amplification](https://doi.org/10.1145/1236457.1236459) - Irit Dinur, 2007, bài báo, Journal of the ACM. A combinatorial proof of the PCP theorem: a transformation of constraint graphs that doubles the unsat value, by powering on expanders and composition with an assignment tester. Also builds short proofs for SAT that are checked with a constant number of queries.
- [On the Unique Games Conjecture (Invited Survey)](https://doi.org/10.1109/CCC.2010.19) - Subhash Khot, 2010, bài báo hội nghị, 2010 IEEE 25th Annual Conference on Computational Complexity. A survey of the Unique Games Conjecture, its consequences for the hardness of approximation and the attempts to prove or refute it.
- [Subexponential Algorithms for Unique Games and Related Problems](https://doi.org/10.1145/2775105) - Sanjeev Arora, Boaz Barak và cs., 2015, bài báo, Journal of the ACM. Gives an algorithm for Unique Games and related problems such as small set expansion that runs in subexponential time.
- [Pseudorandom sets in Grassmann graph have near-perfect expansion](https://doi.org/10.4007/annals.2023.198.1.1) - Subhash Khot, Dor Minzer và cs., 2023, bài báo, Annals of Mathematics. Completes the proof of the 2-to-2 games conjecture with imperfect completeness.
- [MIP*=RE](https://arxiv.org/abs/2001.04383) - Zhengfeng Ji, Anand Natarajan và cs., 2020, bản thảo (miễn phí). Proves that multiprover interactive proofs with entangled provers can verify every recursively enumerable language, which gives a negative answer to Tsirelson's problem.

## Nguồn trong kế hoạch

Arora and Barak, Computational Complexity (2009), chapters 11, 18 and 22; Dinur, The PCP theorem by gap amplification (J. ACM, 2007); Khot, On the Unique Games Conjecture (Proc. CCC, 2010).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Irit Dinur** - Các tập: [D9](../volumes/D9-boolean-functions.md), [D14](../volumes/D14-computational-complexity.md), [D16](../volumes/D16-pseudorandomness.md), [D25](../volumes/D25-probabilistically-checkable-proofs.md), [C7](../volumes/C7-combinatorial-optimization.md). Số công trình được trích dẫn: 6.
- **Subhash Khot** - Các tập: [D9](../volumes/D9-boolean-functions.md), [D14](../volumes/D14-computational-complexity.md), [D25](../volumes/D25-probabilistically-checkable-proofs.md), [C7](../volumes/C7-combinatorial-optimization.md). Số công trình được trích dẫn: 6.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Pseudorandom sets in Grassmann graph have near-perfect expansion](https://doi.org/10.4007/annals.2023.198.1.1) - Subhash Khot, Dor Minzer và cs., 2023, bài báo, Annals of Mathematics. Completes the proof of the 2-to-2 games conjecture with imperfect completeness.
- [Locally testable codes with constant rate, distance, and locality](https://doi.org/10.1145/3519935.3520024) - Irit Dinur, Shai Evra và cs., 2022, bài báo hội nghị (miễn phí), Proceedings of the 54th Annual ACM SIGACT Symposium on Theory of Computing (STOC 2022). Builds the first locally testable codes with constant rate, distance and locality, from a two-dimensional left-right Cayley complex.
- [MIP*=RE](https://arxiv.org/abs/2001.04383) - Zhengfeng Ji, Anand Natarajan và cs., 2020, bản thảo (miễn phí). Proves that multiprover interactive proofs with entangled provers can verify every recursively enumerable language, which gives a negative answer to Tsirelson's problem.

## Nghiên cứu gần đây trong kế hoạch

Arora, Barak and Steurer (2010) gave a subexponential algorithm for Unique Games. Khot, Minzer and Safra (2018) proved the 2-to-2 games theorem. Ji, Natarajan, Vidick, Wright and Yuen (2020) proved MIP* = RE. Dinur, Evra, Livne, Lubotzky and Mozes, and Panteleev and Kalachev (2022), built locally testable codes with constant rate, distance and locality. Gap-ETH gave tight inapproximability results in parameterized complexity. PCPs of linear size with constant queries are open. As of December 2026 no refereed proof is known of the Unique Games Conjecture; a preprint of OpenAI of September 2026 claims one.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
