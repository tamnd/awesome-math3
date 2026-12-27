# P9 Random Matrices

Trang này bằng tiếng Anh: [English](../../volumes/P9-random-matrices.md).

[Awesome Math 3.0](../README.md) / [Xác suất và thống kê](../shelves/P-probability-and-statistics.md) / P9

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [P8 Xác suất nhiều chiều](../volumes/P8-high-dimensional-probability.md), [N5 Giải tích phức](../volumes/N5-complex-analysis.md).

Đọc tiếp: [T18 The Riemann Zeta Function](../volumes/T18-riemann-zeta-function.md), [P13 Interacting Particles and KPZ Universality](../volumes/P13-kpz-universality.md).

## Vì sao nên đọc

The eigenvalues of a large random matrix follow laws that do not depend on the law of the entries, and the same laws appear in nuclear physics, in the zeros of the zeta function and in growth models. This volume proves the global laws and brings you to the central result of the field since 2010: local universality.

**Cột mốc.** Bulk universality for Wigner matrices (Erdős, Schlein and Yau; Tao and Vu; around 2011): the local eigenvalue statistics in the bulk of the spectrum are those of the Gaussian ensembles, by the local semicircle law and Dyson Brownian motion.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Topics in Random Matrix Theory](https://terrytao.files.wordpress.com/2011/02/matrix-book.pdf) - Terence Tao, 2012, sách (miễn phí), American Mathematical Society. [doi](https://doi.org/10.1090/gsm/132). A free draft of a graduate text that starts with concentration of measure and the operator norm, then proves the semicircle and circular laws and gives the main ideas of local universality.
- [A Dynamical Approach to Random Matrix Theory](https://doi.org/10.1090/cln/028) - László Erdős và Horng-Tzer Yau, 2017, sách, American Mathematical Society. Lecture notes that prove local laws and the universality of local eigenvalue statistics for Wigner matrices with Dyson Brownian motion, in a three step method with full proofs.
- [An Introduction to Random Matrices](https://doi.org/10.1017/cbo9780511801334) - Greg W. Anderson, Alice Guionnet và cs., 2009, sách, Cambridge University Press. A graduate text that proves the semicircle law, the Tracy and Widom limits and large deviations for Wigner and Gaussian ensembles, and adds free probability and the stochastic calculus that the proofs use.

## Các chương trong kế hoạch

1 The Wigner semicircle law by moments; 2 The Stieltjes transform; 3 The Marchenko-Pastur law; 4 Gaussian ensembles and their determinantal structure; 5 Orthogonal polynomials and the sine kernel; 6 The Tracy-Widom distribution; 7 Free probability; 8 The circular law; 9 The local semicircle law; 10 Dyson Brownian motion; 11 Bulk universality.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Topics in Random Matrix Theory](https://terrytao.files.wordpress.com/2011/02/matrix-book.pdf) - Terence Tao, 2012, sách (miễn phí), American Mathematical Society. [doi](https://doi.org/10.1090/gsm/132). A free draft of a graduate text that starts with concentration of measure and the operator norm, then proves the semicircle and circular laws and gives the main ideas of local universality.
- [An Introduction to Random Matrices](https://doi.org/10.1017/cbo9780511801334) - Greg W. Anderson, Alice Guionnet và cs., 2009, sách, Cambridge University Press. A graduate text that proves the semicircle law, the Tracy and Widom limits and large deviations for Wigner and Gaussian ensembles, and adds free probability and the stochastic calculus that the proofs use.
- [A Dynamical Approach to Random Matrix Theory](https://doi.org/10.1090/cln/028) - László Erdős và Horng-Tzer Yau, 2017, sách, American Mathematical Society. Lecture notes that prove local laws and the universality of local eigenvalue statistics for Wigner matrices with Dyson Brownian motion, in a three step method with full proofs.

## Nguồn trong kế hoạch

Anderson, Guionnet and Zeitouni, An Introduction to Random Matrices (2010); Erdős and Yau, A Dynamical Approach to Random Matrix Theory (2017); Tao, Topics in Random Matrix Theory (2012).

### Nghiên cứu gần đây trong kế hoạch

Tao and Vu (2010) proved the circular law under a second moment. Tikhomirov (2020) proved that a random n by n sign matrix is singular with probability (1/2 + o(1))^n. Bordenave and Collins (2019) proved strong convergence for random permutation matrices, and Hide and Magee (2023) used strong convergence to show that random covers of hyperbolic surfaces have near-optimal spectral gap. Cipolloni, Erdős and Schröder proved eigenstate thermalization for Wigner matrices (2021). Delocalization of eigenvectors of random band matrices in the expected range of band widths was proved in work of 2024 and 2025.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/LinearAlgebra/Matrix/Hermitian.lean`, `Mathlib/Analysis/Matrix/Spectrum.lean`; random matrices have little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
