# P16 Causal Inference

Trang này bằng tiếng Anh: [English](../../volumes/P16-causal-inference.md).

[Awesome Math 3.0](../README.md) / [Xác suất và thống kê](../shelves/P-probability-and-statistics.md) / P16

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [P7 Thống kê toán học](../volumes/P7-mathematical-statistics.md).

## Vì sao nên đọc

Correlation does not give causation, but under stated assumptions data can. This volume gives the two languages of causal inference (potential outcomes and causal graphs), the conditions under which an effect can be identified, and the modern estimators that are efficient even when nuisance functions are learned by flexible methods.

**Cột mốc.** Semiparametric efficiency for the average treatment effect, and double machine learning (Chernozhukov, Chetverikov, Demirer, Duflo, Hansen, Newey and Robins, 2018): with Neyman-orthogonal scores and cross-fitting, the estimator is root-n consistent and efficient.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Causal Inference: What If](https://miguelhernan.org/whatifbook) - Miguel A. Hernán và James M. Robins, 2020, sách (miễn phí), Chapman and Hall/CRC. A free text on causal inference from observational data, with inverse probability weighting, the g-formula, g-estimation and time-varying treatments, plus code for each chapter.
- [Causal Inference for Statistics, Social, and Biomedical Sciences: An Introduction](https://doi.org/10.1017/CBO9781139025751) - Guido W. Imbens và Donald B. Rubin, 2015, sách, Cambridge University Press. Develops the potential outcomes model from randomized experiments to observational studies, with propensity scores, matching, trimming and sensitivity analysis.
- [Causality: Models, Reasoning, and Inference](https://doi.org/10.1017/CBO9780511803161) - Judea Pearl, 2009, sách, Cambridge University Press. A book on structural causal models, causal graphs, the do-calculus, the back-door and front-door criteria and counterfactuals.

## Các chương trong kế hoạch

1 Potential outcomes; 2 Randomized experiments and Fisher's exact tests; 3 Neyman's design-based inference; 4 Observational studies: ignorability and propensity scores; 5 Causal graphs and structural models; 6 d-separation and the backdoor criterion; 7 The do-calculus and identification; 8 Instrumental variables; 9 Difference in differences and synthetic control; 10 Regression discontinuity; 11 Sensitivity analysis; 12 Semiparametric efficiency, double robustness and double machine learning.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Causal Inference: What If](https://miguelhernan.org/whatifbook) - Miguel A. Hernán và James M. Robins, 2020, sách (miễn phí), Chapman and Hall/CRC. A free text on causal inference from observational data, with inverse probability weighting, the g-formula, g-estimation and time-varying treatments, plus code for each chapter.
- [Causality: Models, Reasoning, and Inference](https://doi.org/10.1017/CBO9780511803161) - Judea Pearl, 2009, sách, Cambridge University Press. A book on structural causal models, causal graphs, the do-calculus, the back-door and front-door criteria and counterfactuals.
- [Causal Inference for Statistics, Social, and Biomedical Sciences: An Introduction](https://doi.org/10.1017/CBO9781139025751) - Guido W. Imbens và Donald B. Rubin, 2015, sách, Cambridge University Press. Develops the potential outcomes model from randomized experiments to observational studies, with propensity scores, matching, trimming and sensitivity analysis.
- [Double/debiased machine learning for treatment and structural parameters](https://doi.org/10.1111/ectj.12097) - Victor Chernozhukov, Denis Chetverikov và cs., 2018, bài báo (miễn phí), The Econometrics Journal. Shows how Neyman orthogonal scores and cross-fitting give root-n inference for treatment effects when machine learning methods estimate the nuisance functions.
- [Estimation and Inference of Heterogeneous Treatment Effects using Random Forests](https://doi.org/10.1080/01621459.2017.1319839) - Stefan Wager và Susan Athey, 2018, bài báo (miễn phí), Journal of the American Statistical Association. Introduces causal forests and proves that their estimates of conditional treatment effects are consistent and asymptotically normal, so you can build confidence intervals.

## Nguồn trong kế hoạch

Imbens and Rubin, Causal Inference for Statistics, Social, and Biomedical Sciences (2015); Pearl, Causality (2nd ed., 2009); Hernán and Robins, Causal Inference: What If (2020).

### Nghiên cứu gần đây trong kế hoạch

Chernozhukov and coauthors (2018) introduced double machine learning, and Wager and Athey (2018) built causal forests for heterogeneous effects. Goodman-Bacon (2021) and Callaway and Sant'Anna (2021) showed the problems of two-way fixed effects under staggered adoption and gave estimators that avoid them. Peters, Bühlmann and Meinshausen (2016) introduced invariant causal prediction. VanderWeele and Ding (2017) introduced the E-value for sensitivity analysis. Card, Angrist and Imbens received the 2021 Nobel Memorial Prize in Economic Sciences, the last two for the analysis of causal relationships.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
