# F20 Reverse Mathematics

Trang này bằng tiếng Anh: [English](../../volumes/F20-reverse-mathematics.md).

[Awesome Math 3.0](../README.md) / [Nền tảng](../shelves/F-foundations.md) / F20

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [F13 Lý thuyết chứng minh](../volumes/F13-proof-theory.md), [G1 Tôpô](../volumes/G1-topology.md).

## Vì sao nên đọc

Reverse mathematics asks which axioms a theorem needs, and finds that most theorems of classical mathematics are equivalent to one of five systems. Ramsey's theorem for pairs is the famous exception, and the study of the theorems below it is an active field that joins computability and proof theory.

**Cột mốc.** Liu's theorem (2012): Ramsey's theorem for pairs and two colours does not imply weak König's lemma over $\mathrm{RCA}_0$.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Slicing the Truth: On the Computable and Reverse Mathematics of Combinatorial Principles](https://math.uchicago.edu/~drh/Papers/Papers/rm.pdf) - Denis R. Hirschfeldt, 2014, sách (miễn phí), World Scientific. [doi](https://doi.org/10.1142/9208). Lecture notes on computable and reverse mathematics, from König's lemma to Ramsey's theorem for pairs, with stability, cohesiveness, Mathias forcing and conservation results; the author gives a free preprint.
- [Reverse Mathematics: Problems, Reductions, and Proofs](https://doi.org/10.1007/978-3-031-11367-3) - Damir D. Dzhafarov và Carl Mummert, 2022, sách, Springer. A textbook that treats theorems as problems and compares them by computable, Weihrauch and provability reductions, with a long part on Ramsey's theorem and its consequences.
- [Subsystems of Second Order Arithmetic](https://doi.org/10.1017/CBO9780511581007) - Stephen G. Simpson, 2009, sách, Cambridge University Press. A book on reverse mathematics that sorts theorems of ordinary mathematics by the five subsystems of second order arithmetic that prove them, with the models of each system.

## Các chương trong kế hoạch

1 Which axioms prove which theorems; 2 Second-order arithmetic and $\mathrm{RCA}_0$; 3 Weak König's lemma: compactness, the Heine-Borel theorem and the completeness theorem; 4 Arithmetic comprehension: Bolzano-Weierstrass and König's lemma; 5 $\mathrm{ATR}_0$ and the comparability of well-orders; 6 $\Pi^1_1$ comprehension and the Cantor-Bendixson theorem; 7 Conservation results and first-order parts; 8 Ramsey's theorem for pairs: Seetapun, Cholak-Jockusch-Slaman and Liu; 9 The zoo below arithmetic comprehension; 10 Weihrauch reducibility and computable reducibility; 11 Higher-order reverse mathematics; 12 Open problems.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Slicing the Truth: On the Computable and Reverse Mathematics of Combinatorial Principles](https://math.uchicago.edu/~drh/Papers/Papers/rm.pdf) - Denis R. Hirschfeldt, 2014, sách (miễn phí), World Scientific. [doi](https://doi.org/10.1142/9208). Lecture notes on computable and reverse mathematics, from König's lemma to Ramsey's theorem for pairs, with stability, cohesiveness, Mathias forcing and conservation results; the author gives a free preprint.
- [Subsystems of Second Order Arithmetic](https://doi.org/10.1017/CBO9780511581007) - Stephen G. Simpson, 2009, sách, Cambridge University Press. A book on reverse mathematics that sorts theorems of ordinary mathematics by the five subsystems of second order arithmetic that prove them, with the models of each system.
- [Reverse Mathematics: Problems, Reductions, and Proofs](https://doi.org/10.1007/978-3-031-11367-3) - Damir D. Dzhafarov và Carl Mummert, 2022, sách, Springer. A textbook that treats theorems as problems and compares them by computable, Weihrauch and provability reductions, with a long part on Ramsey's theorem and its consequences.

## Nguồn trong kế hoạch

Simpson, Subsystems of Second Order Arithmetic (2009); Hirschfeldt, Slicing the Truth (2014); Dzhafarov and Mummert, Reverse Mathematics: Problems, Reductions, and Proofs (2022).

## Nghiên cứu gần đây trong kế hoạch

Liu's theorem (2012); Chong, Slaman and Yang's proof that stable Ramsey's theorem for pairs does not imply Ramsey's theorem for pairs over $\mathrm{RCA}_0$ (2014), and the separation of the two over ω-models (Monin and Patey); the conservation results for Ramsey's theorem for pairs of Patey and Yokoyama (2018); Weihrauch complexity as the finer measure of the strength of theorems (survey of Brattka, Gherardi and Pauly, 2021); the higher-order reverse mathematics of Normann and Sanders, which finds that the uncountability of the reals is hard to prove in higher-order systems; Dzhafarov and Mummert's book (2022), which unifies the reductions; the exact first-order strength of Ramsey's theorem for pairs, open.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support. `Mathlib/Computability` gives the computable sets that build ω-models, and `Mathlib/ModelTheory` the language of second-order arithmetic as a two-sorted first-order theory; the equivalences are stated as theorems about ω-models, with a written reason for those that need nonstandard models.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `185b47e`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.62. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
