# T18 The Riemann Zeta Function

Trang này bằng tiếng Anh: [English](../../volumes/T18-riemann-zeta-function.md).

[Awesome Math 3.0](../README.md) / [Lý thuyết số](../shelves/T-number-theory.md) / T18

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [T3 Lý thuyết số giải tích](../volumes/T3-analytic-number-theory.md), [P9 Random Matrices](../volumes/P9-random-matrices.md).

## Vì sao nên đọc

As of December 2026 no refereed proof is known of the Riemann hypothesis, and a preprint of OpenAI of that month claims one. Much is known about the zeta function: how many zeros lie on the critical line, how large $|\zeta(1/2 + it)|$ can be, and why its zeros repel like the eigenvalues of random matrices. This volume brings you to the results of the last decade, which join analytic number theory with probability.

**Cột mốc.** Selberg's central limit theorem: as $t$ ranges over $[T, 2T]$, the quantity $\log|\zeta(1/2 + it)| / \sqrt{\tfrac{1}{2} \log\log T}$ tends in distribution to a standard Gaussian.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- **The Riemann Zeta-Function: Theory and Applications** - Aleksandar Ivić, 2003, sách, Dover Publications. The Dover reprint of the book of 1985, which treats the zeros, mean values, power moments and the divisor problem with the methods of exponential sums.

## Các chương trong kế hoạch

1 The zeta function revisited; 2 Counting zeros and the Riemann-von Mangoldt formula; 3 Zeros on the critical line: Hardy, Selberg, Levinson; 4 Zero-density estimates; 5 Large values of Dirichlet polynomials and the Guth-Maynard bound; 6 Moments: Hardy-Littlewood, Ingham and the conjectures; 7 Random matrix models: Montgomery's pair correlation and Keating-Snaith; 8 Conditional bounds for moments; 9 Selberg's central limit theorem; 10 Maxima in short intervals and the Fyodorov-Hiary-Keating conjecture; 11 The de Bruijn-Newman constant; 12 Universality and the Lindelöf hypothesis.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- **The Riemann Zeta-Function: Theory and Applications** - Aleksandar Ivić, 2003, sách, Dover Publications. The Dover reprint of the book of 1985, which treats the zeros, mean values, power moments and the divisor problem with the methods of exponential sums.
- [Moments of the Riemann zeta function](https://doi.org/10.4007/annals.2009.170.981) - Kannan Soundararajan, 2009, bài báo, Annals of Mathematics. Assumes the Riemann hypothesis and gets upper bounds for all moments of the zeta function on the critical line that miss the conjectured order by a small power of log T.
- [Sharp conditional bounds for moments of the Riemann zeta function](https://arxiv.org/abs/1305.4618) - Adam J. Harper, 2013, bản thảo (miễn phí). Assumes the Riemann hypothesis and gets upper bounds for the moments of the zeta function of the conjectured order of magnitude.

## Nguồn trong kế hoạch

Titchmarsh, The Theory of the Riemann Zeta-Function (1986); Ivić, The Riemann Zeta-Function (1985); Montgomery and Vaughan, Multiplicative Number Theory I (2007).

### Nghiên cứu gần đây trong kế hoạch

A new large value estimate for Dirichlet polynomials and the improved zero-density bound of Guth and Maynard (2024); the proof that the de Bruijn-Newman constant is non-negative (Rodgers and Tao, 2020); sharp conditional bounds for moments (Soundararajan, 2009; Harper, 2013); the Fyodorov-Hiary-Keating conjecture on maxima in short intervals (Arguin, Bourgade and Radziwiłł); more than five twelfths of the zeros on the critical line (Pratt, Robles, Zaharescu and Zeindler, 2020); the verification of the Riemann hypothesis up to height $3 \cdot 10^{12}$ (Platt and Trudgian, 2021).

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/NumberTheory/LSeries` (`RiemannZeta.lean`, `HardyZ.lean`, `RiemannZetaLogDeriv.lean`, `ZetaZeros.lean`), `Mathlib/NumberTheory/ZetaValues.lean`. The theorems on zeros and moments have little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
