# P18 Distribution-Free Inference

Trang này bằng tiếng Anh: [English](../../volumes/P18-distribution-free-inference.md).

[Awesome Math 3.0](../README.md) / [Xác suất và thống kê](../shelves/P-probability-and-statistics.md) / P18

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 350 trang.

## Trước và sau

Đọc trước: [P7 Thống kê toán học](../volumes/P7-mathematical-statistics.md).

## Vì sao nên đọc

A prediction from a neural network comes with no error bar. Conformal prediction adds one that is valid in finite samples under exchangeability only, whatever the model. This volume teaches that method, its relatives for variable selection (knockoffs), and the new theory of e-values and test martingales, which gives inference that stays valid when you look at the data as it arrives.

**Cột mốc.** Anytime-valid inference: Ville's inequality for test supermartingales, and universal inference (Wasserman, Ramdas and Balakrishnan, 2020), which gives valid tests and confidence sets in any model with a likelihood.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Algorithmic Learning in a Random World](https://doi.org/10.1007/978-3-031-06649-8) - Vladimir Vovk, Alexander Gammerman và cs., 2022, sách, Springer. A book on conformal prediction, with validity under exchangeability, conformal predictive distributions, Venn predictors and online testing of exchangeability.

## Các chương trong kế hoạch

1 Exchangeability; 2 Permutation tests revisited; 3 Conformal prediction: full and split; 4 Conditional coverage and why it cannot be had for free; 5 The jackknife+ and cross-conformal methods; 6 Conformal prediction under distribution shift; 7 The false discovery rate and knockoffs; 8 Model-X knockoffs; 9 E-values; 10 Test martingales and Ville's inequality; 11 Anytime-valid inference and universal inference.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Algorithmic Learning in a Random World](https://doi.org/10.1007/978-3-031-06649-8) - Vladimir Vovk, Alexander Gammerman và cs., 2022, sách, Springer. A book on conformal prediction, with validity under exchangeability, conformal predictive distributions, Venn predictors and online testing of exchangeability.
- [Controlling the false discovery rate via knockoffs](https://doi.org/10.1214/15-AOS1337) - Rina Foygel Barber và Emmanuel J. Candès, 2015, bài báo (miễn phí), The Annals of Statistics. Introduces the knockoff filter, which selects variables in linear regression with exact false discovery rate control in finite samples.
- [Distribution-Free Predictive Inference for Regression](https://doi.org/10.1080/01621459.2017.1307116) - Jing Lei, Max G'Sell và cs., 2018, bài báo (miễn phí), Journal of the American Statistical Association. Studies full and split conformal prediction intervals for regression, proves their coverage and length properties and uses them for variable importance.
- [Conformal Prediction: A Gentle Introduction](https://doi.org/10.1561/2200000101) - Anastasios N. Angelopoulos và Stephen Bates, 2023, bài báo (miễn phí), Foundations and Trends in Machine Learning. A hands-on introduction to split conformal prediction and conformal risk control, with worked examples and code for classification and regression.
- [Game-Theoretic Statistics and Safe Anytime-Valid Inference](https://doi.org/10.1214/23-STS894) - Aaditya Ramdas, Peter Grünwald và cs., 2023, bài báo (miễn phí), Statistical Science. A survey of e-values, test martingales and confidence sequences, which give tests and intervals that stay valid when you stop sampling at any time.

## Nguồn trong kế hoạch

Vovk, Gammerman and Shafer, Algorithmic Learning in a Random World (2nd ed., 2022); Angelopoulos and Bates, Conformal prediction: a gentle introduction (Found. Trends Mach. Learn., 2023); Ramdas, Grünwald, Vovk and Shafer, Game-theoretic statistics and safe anytime-valid inference (Statist. Sci., 2023).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Glenn Shafer** - Các tập: [P18](../volumes/P18-distribution-free-inference.md). Số công trình được trích dẫn: 2.
- **Vladimir Vovk** - Các tập: [P18](../volumes/P18-distribution-free-inference.md). Số công trình được trích dẫn: 2.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Conformal Prediction: A Gentle Introduction](https://doi.org/10.1561/2200000101) - Anastasios N. Angelopoulos và Stephen Bates, 2023, bài báo (miễn phí), Foundations and Trends in Machine Learning. A hands-on introduction to split conformal prediction and conformal risk control, with worked examples and code for classification and regression.
- [Game-Theoretic Statistics and Safe Anytime-Valid Inference](https://doi.org/10.1214/23-STS894) - Aaditya Ramdas, Peter Grünwald và cs., 2023, bài báo (miễn phí), Statistical Science. A survey of e-values, test martingales and confidence sequences, which give tests and intervals that stay valid when you stop sampling at any time.

### Nghiên cứu gần đây trong kế hoạch

Lei, G'Sell, Rinaldo, Tibshirani and Wasserman (2018) set out split conformal prediction for regression, and Barber, Candès, Ramdas and Tibshirani (2021) introduced the jackknife+. Barber and Candès (2015) introduced knockoffs, and Candès, Fan, Janson and Lv (2018) model-X knockoffs. Vovk and Wang (2021) set out the theory of e-values, and Wang and Ramdas (2022) the e-BH procedure. Ramdas, Grünwald, Vovk and Shafer (2023) surveyed game-theoretic statistics and safe anytime-valid inference.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Probability/Martingale`; conformal prediction has little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
