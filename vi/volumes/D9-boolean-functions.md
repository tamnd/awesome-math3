# D9 Boolean Functions

Trang này bằng tiếng Anh: [English](../../volumes/D9-boolean-functions.md).

[Awesome Math 3.0](../README.md) / [Toán rời rạc](../shelves/D-discrete-mathematics.md) / D9

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 350 trang.

## Trước và sau

Đọc trước: [D4 Phương pháp xác suất](../volumes/D4-probabilistic-method.md).

Đọc tiếp: [D24 Circuit and Proof Complexity](../volumes/D24-circuit-and-proof-complexity.md), [D25 Probabilistically Checkable Proofs](../volumes/D25-probabilistically-checkable-proofs.md).

## Vì sao nên đọc

A Boolean function on n bits has a Fourier expansion, and its coefficients tell you how stable the function is to noise, which bits matter, and how hard the function is to compute or to learn. This volume teaches that analysis and its uses in voting theory, random graphs and complexity.

**Cột mốc.** The majority is stablest theorem (Mossel, O'Donnell and Oleszkiewicz, 2010), proved by the invariance principle: among functions with small influences, majority is the most stable to noise.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Analysis of Boolean Functions](https://arxiv.org/abs/2105.10386) - Ryan O'Donnell, 2014, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781139814782). The main text of the volume, from Fourier expansion, influences and noise stability to hypercontractivity, the invariance principle and majority is stablest, with exercises.
- [Noise Sensitivity of Boolean Functions and Percolation](https://doi.org/10.1017/cbo9781139924160) - Christophe Garban và Jeffrey E. Steif, 2014, sách, Cambridge University Press. Uses Fourier analysis of Boolean functions to prove noise sensitivity of crossing events in planar percolation, with hypercontractivity, randomized algorithms and the spectral sample.

## Các chương trong kế hoạch

1 The Fourier expansion on the cube; 2 Linearity testing; 3 Influences and the Poincaré inequality; 4 Degree, sensitivity and Huang's theorem; 5 Noise stability and Arrow's theorem; 6 Spectral concentration and learning; 7 Hypercontractivity; 8 The Kahn-Kalai-Linial theorem; 9 Friedgut's junta theorem; 10 Sharp thresholds: Russo-Margulis and Friedgut-Kalai; 11 Gaussian space and the invariance principle; 12 Majority is stablest.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Analysis of Boolean Functions](https://arxiv.org/abs/2105.10386) - Ryan O'Donnell, 2014, sách (miễn phí), Cambridge University Press. [doi](https://doi.org/10.1017/CBO9781139814782). The main text of the volume, from Fourier expansion, influences and noise stability to hypercontractivity, the invariance principle and majority is stablest, with exercises.
- [Noise Sensitivity of Boolean Functions and Percolation](https://doi.org/10.1017/cbo9781139924160) - Christophe Garban và Jeffrey E. Steif, 2014, sách, Cambridge University Press. Uses Fourier analysis of Boolean functions to prove noise sensitivity of crossing events in planar percolation, with hypercontractivity, randomized algorithms and the spectral sample.
- [Noise stability of functions with low influences: Invariance and optimality](https://doi.org/10.4007/annals.2010.171.295) - Elchanan Mossel, Ryan O'Donnell và cs., 2010, bài báo, Annals of Mathematics. Proves the invariance principle for low-degree polynomials and from it the majority is stablest theorem, the milestone of the volume.
- [Concentration on the Boolean hypercube via pathwise stochastic analysis](https://doi.org/10.1007/s00222-022-01135-8) - Ronen Eldan và Renan Gross, 2022, bài báo, Inventiones Mathematicae. Proves a conjecture of Talagrand, a lower bound on the sum of square roots of the influences of a Boolean function in terms of its variance, by stochastic analysis on the cube.
- [Pseudorandom sets in Grassmann graph have near-perfect expansion](https://doi.org/10.4007/annals.2023.198.1.1) - Subhash Khot, Dor Minzer và cs., 2023, bài báo, Annals of Mathematics. Proves that sets in the Grassmann graph with no local structure expand almost fully, which completes the proof of the 2-to-2 games theorem.

## Nguồn trong kế hoạch

O'Donnell, Analysis of Boolean Functions (2014); Garban and Steif, Noise Sensitivity of Boolean Functions and Percolation (2014).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Ryan O'Donnell** - Các tập: [D9](../volumes/D9-boolean-functions.md). Số công trình được trích dẫn: 2.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Pseudorandom sets in Grassmann graph have near-perfect expansion](https://doi.org/10.4007/annals.2023.198.1.1) - Subhash Khot, Dor Minzer và cs., 2023, bài báo, Annals of Mathematics. Proves that sets in the Grassmann graph with no local structure expand almost fully, which completes the proof of the 2-to-2 games theorem.
- [Concentration on the Boolean hypercube via pathwise stochastic analysis](https://doi.org/10.1007/s00222-022-01135-8) - Ronen Eldan và Renan Gross, 2022, bài báo, Inventiones Mathematicae. Proves a conjecture of Talagrand, a lower bound on the sum of square roots of the influences of a Boolean function in terms of its variance, by stochastic analysis on the cube.

### Nghiên cứu gần đây trong kế hoạch

Huang (2019) proved the sensitivity conjecture with a two-page argument on signed adjacency matrices of the cube. Eldan and Gross (2022) proved Talagrand's conjecture on the sum of square roots of influences by stochastic analysis. The Kahn-Kalai conjecture was proved by Park and Pham (2022). Khot, Minzer and Safra (2018) used the analysis of functions on the Grassmann graph to prove the 2-to-2 games theorem. The Fourier entropy-influence conjecture and the Aaronson-Ambainis conjecture are open.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/Fourier/FiniteAbelian`; Boolean Fourier analysis and hypercontractivity have little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
