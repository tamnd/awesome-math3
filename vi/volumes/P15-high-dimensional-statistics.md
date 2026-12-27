# P15 High-Dimensional Statistics

Trang này bằng tiếng Anh: [English](../../volumes/P15-high-dimensional-statistics.md).

[Awesome Math 3.0](../README.md) / [Xác suất và thống kê](../shelves/P-probability-and-statistics.md) / P15

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [P7 Thống kê toán học](../volumes/P7-mathematical-statistics.md).

## Vì sao nên đọc

Modern data often have more variables than observations, and classical asymptotics then break. This volume shows what can still be estimated when the truth is sparse or of low rank, with matching lower bounds, and it ends at a new kind of question: when is a statistically possible task impossible for efficient algorithms?

**Cột mốc.** The statistical and computational gap for sparse principal components (Berthet and Rigollet, 2013): the detection threshold that an efficient algorithm can reach is worse than the information-theoretic one, unless planted clique is easy.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Introduction to High-Dimensional Statistics](https://doi.org/10.1201/9781003158745) - Christophe Giraud, 2021, sách, Chapman and Hall/CRC. A short course on model selection, sparse regression, multiple testing, low-rank estimation and clustering in high dimension, with exercises after each chapter.
- [Statistics for High-Dimensional Data: Methods, Theory and Applications](https://doi.org/10.1007/978-3-642-20192-9) - Peter Bühlmann và Sara van de Geer, 2011, sách, Springer. A graduate text on the lasso and its variants, with oracle inequalities, compatibility conditions, variable selection, stability selection and p-values for sparse models.

## Các chương trong kế hoạch

1 Linear models when p exceeds n; 2 The lasso and basis pursuit; 3 Restricted eigenvalues and oracle inequalities; 4 Minimax lower bounds in high dimension; 5 Sparse covariance estimation and the graphical lasso; 6 Low-rank matrix estimation and matrix completion; 7 The debiased lasso and inference; 8 Nonparametric least squares and local complexity; 9 Approximate message passing; 10 Interpolation and benign overfitting; 11 The low-degree method and computational lower bounds; 12 Sparse principal components and the statistical and computational gap.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Statistics for High-Dimensional Data: Methods, Theory and Applications](https://doi.org/10.1007/978-3-642-20192-9) - Peter Bühlmann và Sara van de Geer, 2011, sách, Springer. A graduate text on the lasso and its variants, with oracle inequalities, compatibility conditions, variable selection, stability selection and p-values for sparse models.
- [Introduction to High-Dimensional Statistics](https://doi.org/10.1201/9781003158745) - Christophe Giraud, 2021, sách, Chapman and Hall/CRC. A short course on model selection, sparse regression, multiple testing, low-rank estimation and clustering in high dimension, with exercises after each chapter.
- [The Dynamics of Message Passing on Dense Graphs, with Applications to Compressed Sensing](https://doi.org/10.1109/TIT.2010.2094817) - Mohsen Bayati và Andrea Montanari, 2011, bài báo (miễn phí), IEEE Transactions on Information Theory. Proves the state evolution formula for approximate message passing with Gaussian matrices, which gives exact asymptotic risks for the lasso and compressed sensing.
- [Confidence Intervals and Hypothesis Testing for High-Dimensional Regression](https://jmlr.org/papers/v15/javanmard14a.html) - Adel Javanmard và Andrea Montanari, 2014, bài báo (miễn phí), Journal of Machine Learning Research. Builds a debiased lasso estimator and uses it to get confidence intervals and p-values for single coefficients in sparse linear regression.
- [Benign overfitting in linear regression](https://doi.org/10.1073/pnas.1907378117) - Peter L. Bartlett, Philip M. Long và cs., 2020, bài báo (miễn phí), Proceedings of the National Academy of Sciences. Gives conditions on the covariance spectrum under which the minimum norm interpolating estimator in linear regression has small prediction risk.

## Nguồn trong kế hoạch

Wainwright, High-Dimensional Statistics (2019); Bühlmann and van de Geer, Statistics for High-Dimensional Data (2011); Giraud, Introduction to High-Dimensional Statistics (2nd ed., 2021).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Andrea Montanari** - Các tập: [P15](../volumes/P15-high-dimensional-statistics.md), [C29](../volumes/C29-theory-of-deep-learning.md). Số công trình được trích dẫn: 3.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Benign overfitting in linear regression](https://doi.org/10.1073/pnas.1907378117) - Peter L. Bartlett, Philip M. Long và cs., 2020, bài báo (miễn phí), Proceedings of the National Academy of Sciences. Gives conditions on the covariance spectrum under which the minimum norm interpolating estimator in linear regression has small prediction risk.

### Nghiên cứu gần đây trong kế hoạch

Candès and Recht (2009) and Candès and Tao (2010) proved that matrix completion by convex optimization reaches near-optimal sample size. Bayati and Montanari (2011) proved the state evolution of approximate message passing, which gives the exact asymptotic risk of the lasso. Javanmard and Montanari, van de Geer and others, and Zhang and Zhang (2014) built confidence intervals from the debiased lasso. Bartlett, Long, Lugosi and Tsigler (2020) found when interpolating least squares generalizes. Hopkins (2018) and others developed the low-degree method for computational lower bounds. Buhai, Hsieh, Jain and Kothari (preprint, 2025) proved that the quasi-polynomial form of the low-degree conjecture is false. For which problems the low-degree prediction is correct is open.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
