# X13 Mathematics and Machine Learning

Trang này bằng tiếng Anh: [English](../../volumes/X13-mathematics-and-machine-learning.md).

[Awesome Math 3.0](../README.md) / [Hướng nghiên cứu mới](../shelves/X-frontiers.md) / X13

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [F24 Large-Scale Formalization](../volumes/F24-large-scale-formalization.md), [C12 Mathematics of Machine Learning](../volumes/C12-mathematics-of-machine-learning.md), [D7 Tổ hợp cực trị](../volumes/D7-extremal-combinatorics.md).

## Vì sao nên đọc

Since 2021 machine learning has found counterexamples in graph theory, new constructions in combinatorics, faster matrix multiplication schemes and formal proofs of olympiad problems. This volume teaches what these systems did, how their results were checked, and where the claims stop, so that you can use them and judge them.

**Cột mốc.** The search-and-verify method: a learning system proposes candidates (constructions, programs, proofs) and an exact checker (a program or the Lean kernel) accepts or rejects them; with two worked cases, the cap set constructions of FunSearch and the formal solutions of AlphaProof at the 2024 International Mathematical Olympiad.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Understanding Machine Learning](https://doi.org/10.1017/CBO9781107298019) - Shai Shalev-Shwartz và Shai Ben-David, 2014, sách, Cambridge University Press. A textbook on PAC learning, VC dimension, stochastic gradient descent, neural networks and online learning, the learning theory that the reader needs before the systems of chapters 3 to 9.

## Các chương trong kế hoạch

1 What a machine can contribute to mathematics; 2 Learning as a source of conjectures: knots and Kazhdan-Lusztig polynomials; 3 Reinforcement learning for counterexamples in graph theory; 4 Program search with language models: FunSearch and cap sets; 5 Evolutionary search for algorithms: AlphaTensor and AlphaEvolve; 6 Language models for formal proof: premise selection and tactic prediction; 7 Benchmarks: miniF2F, PutnamBench and their limits; 8 AlphaGeometry and synthetic data; 9 Formal olympiad proofs: AlphaProof and later systems; 10 Autoformalization; 11 How to judge a machine result: verification, reproducibility and credit; 12 Open problems.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Understanding Machine Learning](https://doi.org/10.1017/CBO9781107298019) - Shai Shalev-Shwartz và Shai Ben-David, 2014, sách, Cambridge University Press. A textbook on PAC learning, VC dimension, stochastic gradient descent, neural networks and online learning, the learning theory that the reader needs before the systems of chapters 3 to 9.
- [Advancing mathematics by guiding human intuition with AI](https://doi.org/10.1038/s41586-021-04086-x) - Alex Davies, Petar Veličković và cs., 2021, bài báo (miễn phí), Nature. The paper in which learned models led to a new relation between knot invariants and to a conjecture on Kazhdan-Lusztig polynomials, with the method of attribution that guided the mathematicians, for chapter 2.
- [Mathematics and the formal turn](https://doi.org/10.1090/bull/1832) - Jeremy Avigad, 2024, bài báo (miễn phí), Bulletin of the American Mathematical Society. A survey of the ways that formal proof, proof assistants and related tools can help mathematicians, from checking proofs to search and the communication of mathematics.
- [Is deep learning a useful tool for the pure mathematician?](https://arxiv.org/abs/2304.12602) - Geordie Williamson, 2024, bài báo (miễn phí), Bulletin of the American Mathematical Society. [doi](https://doi.org/10.1090/bull/1829). A pure mathematician's account of neural networks and of the knot and Kazhdan-Lusztig experiments he took part in, with their limits, for chapters 1 and 2.

## Nguồn trong kế hoạch

Williamson, Is deep learning a useful tool for the pure mathematician?, Bull. AMS (2024); Shalev-Shwartz and Ben-David, Understanding Machine Learning (2014); Avigad, Mathematics and the formal turn, Bull. AMS (2024).

## Khóa học

- [Formalising Mathematics](https://www.ma.imperial.ac.uk/~buzzard/xena/formalising-mathematics-2024/) - Imperial College London, Kevin Buzzard, mã nguồn, bài giảng, bài tập (miễn phí). Course handbook in Lean 4 with installation notes, Lean tips and a tactic reference, plus a repository of Lean exercise sheets that use mathlib, for final year undergraduates.

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Geordie Williamson** - Các tập: [A12](../volumes/A12-geometric-representation-theory.md), [X11](../volumes/X11-combinatorial-hodge-theory.md), [X13](../volumes/X13-mathematics-and-machine-learning.md). Số công trình được trích dẫn: 5.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Mathematics and the formal turn](https://doi.org/10.1090/bull/1832) - Jeremy Avigad, 2024, bài báo (miễn phí), Bulletin of the American Mathematical Society. A survey of the ways that formal proof, proof assistants and related tools can help mathematicians, from checking proofs to search and the communication of mathematics.
- [Is deep learning a useful tool for the pure mathematician?](https://arxiv.org/abs/2304.12602) - Geordie Williamson, 2024, bài báo (miễn phí), Bulletin of the American Mathematical Society. [doi](https://doi.org/10.1090/bull/1829). A pure mathematician's account of neural networks and of the knot and Kazhdan-Lusztig experiments he took part in, with their limits, for chapters 1 and 2.
- [Advancing mathematics by guiding human intuition with AI](https://doi.org/10.1038/s41586-021-04086-x) - Alex Davies, Petar Veličković và cs., 2021, bài báo (miễn phí), Nature. The paper in which learned models led to a new relation between knot invariants and to a conjecture on Kazhdan-Lusztig polynomials, with the method of attribution that guided the mathematicians, for chapter 2.

### Nghiên cứu gần đây trong kế hoạch

The use of learned models to find conjectures in knot theory and representation theory (Davies and others, Nature, 2021); counterexamples to conjectures in graph theory by reinforcement learning (Wagner, 2021); matrix multiplication schemes found by AlphaTensor (Fawzi and others, 2022); larger cap sets found by FunSearch (Romera-Paredes and others, Nature, 2023); AlphaGeometry (Trinh and others, Nature, 2024); AlphaProof's formal solutions to four of the six problems of the 2024 International Mathematical Olympiad, a silver-medal score; natural-language solutions to five of the six problems of the 2025 Olympiad by systems from Google DeepMind and OpenAI; AlphaEvolve's scheme for $4 \times 4$ complex matrices with 48 multiplications (2025); the LeanDojo toolkit and the benchmarks miniF2F and PutnamBench.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Mathlib is both the training data and the checker of the systems in chapters 6 to 10: `Mathlib/Tactic` for the automation, `Mathlib/Combinatorics/Additive` and `Mathlib/Combinatorics/SimpleGraph` for the worked cases.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
