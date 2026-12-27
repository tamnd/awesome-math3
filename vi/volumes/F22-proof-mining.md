# F22 Proof Mining

Trang này bằng tiếng Anh: [English](../../volumes/F22-proof-mining.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F22

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 350 trang.

## Trước và sau

Đọc trước: [F13 Lý thuyết chứng minh](../volumes/F13-proof-theory.md), [N7 Giải tích hàm](../volumes/N7-functional-analysis.md).

## Vì sao nên đọc

A proof that a sequence converges often hides an explicit rate, even when it uses compactness or the law of the excluded middle. Proof mining extracts such rates by logical transformations, and gives new quantitative theorems in fixed point theory, ergodic theory and convex optimization.

**Cột mốc.** The logical metatheorems of Kohlenbach and of Gerhardy and Kohlenbach (2005 to 2008) for abstract metric and normed spaces: from a proof of a $\forall\exists$ statement in these theories one extracts a bound that depends only on majorants of the parameters; with a rate of metastability for the mean ergodic theorem as the worked case.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Applied Proof Theory: Proof Interpretations and Their Use in Mathematics](https://doi.org/10.1007/978-3-540-77533-1) - Ulrich Kohlenbach, 2008, sách, Springer. The textbook of proof mining, with modified realizability, functional interpretation and majorizability, and their use to extract bounds from proofs in approximation theory and fixed point theory.
- [Structure and Randomness: Pages from Year One of a Mathematical Blog](https://doi.org/10.1090/mbk/059) - Terence Tao, 2008, sách, American Mathematical Society. Essays from the first year of a mathematical blog, with posts on soft and hard analysis that turn infinitary convergence statements into finitary metastable ones, as proof mining does.

## Các chương trong kế hoạch

1 Kreisel's unwinding and the program of proof mining; 2 Gödel's functional interpretation and its monotone form; 3 Majorizability and the bounded functional interpretation; 4 Logical metatheorems for metric, normed and Hilbert spaces; 5 Metastability: Tao's finitary view of convergence; 6 Rates of metastability for ergodic averages; 7 Fixed point theory: Krasnoselskii-Mann and Halpern iterations; 8 Monotone operators and the proximal point algorithm; 9 Fejér monotone sequences; 10 Open problems and formal proof mining.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Applied Proof Theory: Proof Interpretations and Their Use in Mathematics](https://doi.org/10.1007/978-3-540-77533-1) - Ulrich Kohlenbach, 2008, sách, Springer. The textbook of proof mining, with modified realizability, functional interpretation and majorizability, and their use to extract bounds from proofs in approximation theory and fixed point theory.
- [Structure and Randomness: Pages from Year One of a Mathematical Blog](https://doi.org/10.1090/mbk/059) - Terence Tao, 2008, sách, American Mathematical Society. Essays from the first year of a mathematical blog, with posts on soft and hard analysis that turn infinitary convergence statements into finitary metastable ones, as proof mining does.
- [Gödel's Functional ("Dialectica") Interpretation](https://doi.org/10.1016/S0049-237X(98)80020-7) - Jeremy Avigad và Solomon Feferman, 1998, chương sách, Handbook of Proof Theory. A survey of the Dialectica interpretation, with its definition for Heyting arithmetic in all finite types, its extensions to classical and stronger theories, and the bounds it gives.

## Nguồn trong kế hoạch

Kohlenbach, Applied Proof Theory: Proof Interpretations and their Use in Mathematics (2008); Avigad and Feferman, Gödel's Functional ("Dialectica") Interpretation (Handbook of Proof Theory, 1998); Tao, Structure and Randomness (2008), for metastability.

## Nghiên cứu gần đây trong kế hoạch

The rates of metastability for ergodic averages of Avigad, Gerhardy and Towsner (2010); Kohlenbach's ICM address on proof-theoretic methods in nonlinear analysis (2018); quantitative results on Fejér monotone sequences (Kohlenbach, Leuştean and Nicolae, 2018); rates for Halpern-type iterations and for the proximal point algorithm in Hilbert and CAT(0) spaces; the use of proof mining in convex optimization and in the analysis of algorithms of machine learning; formalized functional interpretations, still small.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/Normed`, `Mathlib/Analysis/InnerProductSpace`, `Mathlib/Dynamics/Ergodic`, `Mathlib/Topology/MetricSpace`; `Mathlib/CategoryTheory/Dialectica` (the Dialectica category). The functional interpretation itself is new work in math3-lean.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `185b47e`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.62. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
