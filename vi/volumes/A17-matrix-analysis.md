# A17 Matrix Analysis

Trang này bằng tiếng Anh: [English](../../volumes/A17-matrix-analysis.md).

[Awesome Math 3.0](../README.md) / [Đại số](../shelves/A-algebra.md) / A17

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [A2 Đại số tuyến tính nâng cao](../volumes/A2-advanced-linear-algebra.md), [N3 Giải tích thực](../volumes/N3-real-analysis.md).

## Vì sao nên đọc

If you know the eigenvalues of $A$ and of $B$, what can you say about those of $A + B$? Questions of this kind run through numerical analysis, quantum information, statistics and combinatorics. This volume gives the inequalities, the majorization theory and the interlacing arguments that answer them, up to the solution of Horn's problem and the method behind the Kadison-Singer theorem.

**Cột mốc.** The solution of Horn's problem: the possible eigenvalues of $A + B$ for Hermitian $A$ and $B$ with given spectra are exactly those that satisfy Horn's inequalities (Klyachko, 1998; Knutson and Tao, 1999).

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Positive Definite Matrices](https://doi.org/10.1515/9781400827787) - Rajendra Bhatia, 2009, sách, Princeton University Press. Treats positive maps, matrix means and the Riemannian geometry of the cone of positive definite matrices, the sequel to the author's Matrix Analysis.

## Các chương trong kế hoạch

1 Unitary similarity, the Schur form and normal matrices; 2 Variational principles and Weyl's inequalities; 3 Majorization and doubly stochastic matrices; 4 The Schur-Horn theorem and Lidskii's theorem; 5 Unitarily invariant norms; 6 Perturbation of eigenvalues and eigenvectors: Bauer-Fike and Davis-Kahan; 7 Positive semidefinite matrices, Schur products and the Loewner order; 8 Matrix monotone and matrix convex functions; 9 Totally positive matrices; 10 Horn's problem and the saturation theorem; 11 Real stable polynomials and interlacing families; 12 The Marcus-Spielman-Srivastava theorem.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Positive Definite Matrices](https://doi.org/10.1515/9781400827787) - Rajendra Bhatia, 2009, sách, Princeton University Press. Treats positive maps, matrix means and the Riemannian geometry of the cone of positive definite matrices, the sequel to the author's Matrix Analysis.
- [Interlacing families I: Bipartite Ramanujan graphs of all degrees](https://doi.org/10.4007/annals.2015.182.1.7) - Adam W. Marcus, Daniel A. Spielman và cs., 2015, bài báo (miễn phí), Annals of Mathematics. Introduces the method of interlacing families of real-rooted polynomials and uses it to show that bipartite Ramanujan graphs of every degree exist.
- [Interlacing families II: Mixed characteristic polynomials and the Kadison-Singer problem](https://doi.org/10.4007/annals.2015.182.1.8) - Adam W. Marcus, Daniel A. Spielman và cs., 2015, bài báo (miễn phí), Annals of Mathematics. Solves the Kadison-Singer problem with bounds on the roots of mixed characteristic polynomials, an argument that uses only linear algebra and real-rooted polynomials.

## Nguồn trong kế hoạch

Horn and Johnson, Matrix Analysis (2013); Bhatia, Matrix Analysis (1997); Bhatia, Positive Definite Matrices (2007).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Adam W. Marcus** - Các tập: [A17](../volumes/A17-matrix-analysis.md), [D22](../volumes/D22-spectral-graph-theory.md). Số công trình được trích dẫn: 2.
- **Daniel A. Spielman** - Các tập: [A17](../volumes/A17-matrix-analysis.md), [D5](../volumes/D5-coding-theory.md), [D22](../volumes/D22-spectral-graph-theory.md), [P8](../volumes/P8-high-dimensional-probability.md), [C4](../volumes/C4-optimization.md). Số công trình được trích dẫn: 8.
- **Nikhil Srivastava** - Các tập: [A17](../volumes/A17-matrix-analysis.md), [D22](../volumes/D22-spectral-graph-theory.md), [P8](../volumes/P8-high-dimensional-probability.md). Số công trình được trích dẫn: 4.

### Nghiên cứu gần đây trong kế hoạch

Interlacing families and the existence of bipartite Ramanujan graphs of every degree, and the proof of the Kadison-Singer conjecture (Marcus, Spielman and Srivastava, 2015); Huang's proof of the sensitivity conjecture (2019) by Cauchy interlacing; matrix concentration inequalities (Tropp, 2012) and their sharp forms by free probability (Bandeira, Boedihardjo and van Handel, 2023); multivariate trace inequalities for quantum information.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/LinearAlgebra/Matrix` (`PosDef.lean`, `Hermitian.lean`), `Mathlib/Analysis/Matrix` (`Spectrum.lean`, `PosDef.lean`, `Order.lean`, `Normed.lean`, `HermitianFunctionalCalculus.lean`), `Mathlib/Analysis/CStarAlgebra`.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
