# C26 Randomized Numerical Linear Algebra

Trang này bằng tiếng Anh: [English](../../volumes/C26-randomized-numerical-linear-algebra.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C26

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 350 trang.

## Trước và sau

Đọc trước: [C3 Đại số tuyến tính số](../volumes/C3-numerical-linear-algebra.md), [P8 Xác suất nhiều chiều](../volumes/P8-high-dimensional-probability.md).

## Vì sao nên đọc

Random sketches compress a large matrix to a small one that keeps the information we need, and they give the fastest known algorithms for low-rank approximation, least squares and trace estimation. This volume proves why the sketches work, with tools from random matrix theory.

**Cột mốc.** The Halko-Martinsson-Tropp bound for the randomized range finder: with a Gaussian sketch and a few extra columns, the expected error is within a small factor of the best rank-k error.

## Các chương trong kế hoạch

1 Why randomize; 2 Tools from random matrix theory; 3 Trace estimation: Hutchinson and Hutch++; 4 The randomized range finder and randomized SVD; 5 Power iteration and block Krylov methods; 6 Subspace embeddings; 7 Sketch-and-solve and sketch-and-precondition for least squares; 8 CUR and interpolative decompositions; 9 Nyström approximation and randomly pivoted Cholesky; 10 Fast solvers for Laplacian systems; 11 Random perturbation and pseudospectral shattering; 12 Fast matrix multiplication and open problems.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Low rank approximation and regression in input sparsity time](https://doi.org/10.1145/2488608.2488620) - Kenneth L. Clarkson và David P. Woodruff, 2013, bài báo hội nghị (miễn phí), Proceedings of the 45th Annual ACM Symposium on Theory of Computing (STOC 2013). Proves that the sparse CountSketch matrix is a subspace embedding, which solves regression and low-rank approximation in time proportional to the number of nonzero entries.
- [OSNAP: Faster Numerical Linear Algebra Algorithms via Sparser Subspace Embeddings](https://doi.org/10.1109/FOCS.2013.21) - Jelani Nelson và Huy L. Nguyen, 2013, bài báo hội nghị (miễn phí), 2013 IEEE 54th Annual Symposium on Foundations of Computer Science (FOCS). Introduces the OSNAP family of sparse subspace embeddings and proves near-optimal bounds on their dimension and sparsity.
- [Sketching as a Tool for Numerical Linear Algebra](https://doi.org/10.1561/0400000060) - David P. Woodruff, 2014, bài báo (miễn phí), Foundations and Trends in Theoretical Computer Science. A monograph on subspace embeddings and their use for least squares, low-rank approximation and regression in input-sparsity time, with lower bounds.
- [Randomized numerical linear algebra: Foundations and algorithms](https://doi.org/10.1017/S0962492920000021) - Per-Gunnar Martinsson và Joel A. Tropp, 2020, bài báo (miễn phí), Acta Numerica. A survey of the field that covers random embeddings, the randomized range finder and SVD, trace estimation, Nystrom approximation, sketched least squares and Krylov methods, with proofs and error bounds.
- [Blendenpik: Supercharging LAPACK's Least-Squares Solver](https://doi.org/10.1137/090767911) - Haim Avron, Petar Maymounkov và cs., 2010, bài báo, SIAM Journal on Scientific Computing. Builds a preconditioner for dense least squares from a randomized sketch and shows that the solver runs faster than LAPACK on large problems.

## Nguồn trong kế hoạch

Martinsson and Tropp, "Randomized numerical linear algebra: foundations and algorithms" (*Acta Numerica*, 2020); Halko, Martinsson and Tropp, "Finding structure with randomness" (*SIAM Review*, 2011); Woodruff, *Sketching as a Tool for Numerical Linear Algebra* (2014); Tropp, *An Introduction to Matrix Concentration Inequalities* (2015).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **David P. Woodruff** - Các tập: [D15](../volumes/D15-randomized-algorithms.md), [P5](../volumes/P5-information-theory.md), [C26](../volumes/C26-randomized-numerical-linear-algebra.md). Số công trình được trích dẫn: 4.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Randomized numerical linear algebra: Foundations and algorithms](https://doi.org/10.1017/S0962492920000021) - Per-Gunnar Martinsson và Joel A. Tropp, 2020, bài báo (miễn phí), Acta Numerica. A survey of the field that covers random embeddings, the randomized range finder and SVD, trace estimation, Nystrom approximation, sketched least squares and Krylov methods, with proofs and error bounds.

## Nghiên cứu gần đây trong kế hoạch

Halko, Martinsson and Tropp (2011) analysed the randomized SVD, and Martinsson and Tropp (2020) surveyed the field. Clarkson and Woodruff (2013) gave sparse embeddings in input-sparsity time, and Nelson and Nguyen (2013) gave OSNAP. Avron, Maymounkov and Toledo (2010) built Blendenpik for least squares. Musco and Musco (2015) proved gap-free bounds for block Krylov methods. Meyer, Musco, Musco and Woodruff (2021) gave Hutch++. Chen, Epperly, Tropp and Webber introduced randomly pivoted Cholesky. Peng and Vempala (2021) solved sparse linear systems faster than matrix multiplication. Kyng and Sachdeva (2016) gave a simple approximate Gaussian elimination for Laplacians. Banks, Garza-Vargas, Kulkarni and Srivastava proved that the eigenproblem can be solved in nearly matrix multiplication time. The exponent ω of matrix multiplication is below 2.372 by papers from 2023 and 2024. Preprints of OpenAI of October and November 2026, not refereed, claim ω ≤ 9/4 and ω = 9/4.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/InnerProductSpace/SingularValues.lean`, `Mathlib/Probability/Moments/SubGaussian.lean`; no random matrix theory.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `90b7cc1`, ngày 1 tháng 1 năm 2027, bản phát hành v0.1.98. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
