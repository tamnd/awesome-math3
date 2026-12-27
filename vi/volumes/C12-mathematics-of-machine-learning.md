# C12 Mathematics of Machine Learning

Trang này bằng tiếng Anh: [English](../../volumes/C12-mathematics-of-machine-learning.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C12

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [P8 Xác suất nhiều chiều](../volumes/P8-high-dimensional-probability.md), [C5 Phân tích dữ liệu](../volumes/C5-data-analysis.md).

Đọc tiếp: [C28 Scientific Machine Learning](../volumes/C28-scientific-machine-learning.md), [C29 Theory of Deep Learning](../volumes/C29-theory-of-deep-learning.md), [C37 Reinforcement Learning](../volumes/C37-reinforcement-learning.md), [X13 Mathematics and Machine Learning](../volumes/X13-mathematics-and-machine-learning.md).

## Vì sao nên đọc

A learning algorithm sees a finite sample and must predict well on new data. This volume gives the theory that says when this is possible and with how many samples, and it treats the optimization and approximation questions behind modern learning.

**Cột mốc.** The fundamental theorem of PAC learning: a class is learnable if and only if its VC dimension is finite, with sample complexity of order (d + log(1/δ))/ε^2 in the agnostic case, and its extension by Rademacher complexity.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Learning Theory from First Principles](https://www.di.ens.fr/~fbach/ltfp_book.pdf) - Francis Bach, 2024, sách (miễn phí), MIT Press. A free text that joins statistical, optimization and approximation theory for kernel methods and neural networks, with chapters on overparameterized models and code for the experiments.
- [Foundations of Machine Learning](https://cs.nyu.edu/~mohri/mlbook/) - Mehryar Mohri, Afshin Rostamizadeh và cs., 2018, sách (miễn phí), MIT Press. [doi](https://doi.org/10.7551/mitpress/10290.001.0001). A free text on learning theory with Rademacher complexity, VC dimension, support vector machines, kernel methods, boosting and online learning, with exercises in each chapter.
- [Understanding Machine Learning](https://doi.org/10.1017/CBO9781107298019) - Shai Shalev-Shwartz và Shai Ben-David, 2014, sách, Cambridge University Press. A textbook on PAC learning, VC dimension, stochastic gradient descent, neural networks and online learning, the learning theory that the reader needs before the systems of chapters 3 to 9.

## Các chương trong kế hoạch

1 The learning problem; 2 PAC learning and finite classes; 3 Uniform convergence and VC dimension; 4 Rademacher complexity; 5 Margins and support vector machines; 6 Kernel methods and reproducing kernel Hilbert spaces; 7 Stability and regularization; 8 Online learning and Littlestone dimension; 9 Boosting; 10 Approximation by neural networks; 11 Optimization for learning; 12 Generative models.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Foundations of Machine Learning](https://cs.nyu.edu/~mohri/mlbook/) - Mehryar Mohri, Afshin Rostamizadeh và cs., 2018, sách (miễn phí), MIT Press. [doi](https://doi.org/10.7551/mitpress/10290.001.0001). A free text on learning theory with Rademacher complexity, VC dimension, support vector machines, kernel methods, boosting and online learning, with exercises in each chapter.
- [Learning Theory from First Principles](https://www.di.ens.fr/~fbach/ltfp_book.pdf) - Francis Bach, 2024, sách (miễn phí), MIT Press. A free text that joins statistical, optimization and approximation theory for kernel methods and neural networks, with chapters on overparameterized models and code for the experiments.
- [Understanding Machine Learning](https://doi.org/10.1017/CBO9781107298019) - Shai Shalev-Shwartz và Shai Ben-David, 2014, sách, Cambridge University Press. A textbook on PAC learning, VC dimension, stochastic gradient descent, neural networks and online learning, the learning theory that the reader needs before the systems of chapters 3 to 9.
- [Neural Tangent Kernel: Convergence and Generalization in Neural Networks](https://proceedings.neurips.cc/paper_files/paper/2018/hash/5a4be1fa34e62bb8a6ec6b91d2462f5a-Abstract.html) - Arthur Jacot, Franck Gabriel và cs., 2018, bài báo hội nghị (miễn phí), Advances in Neural Information Processing Systems 31 (NeurIPS 2018). The paper that defines the neural tangent kernel and proves that in the infinite-width limit gradient descent on a network follows kernel regression with a fixed kernel.
- [Reconciling modern machine-learning practice and the classical bias-variance trade-off](https://doi.org/10.1073/pnas.1903070116) - Mikhail Belkin, Daniel Hsu và cs., 2019, bài báo (miễn phí), Proceedings of the National Academy of Sciences. The paper that describes the double descent curve, where test error falls again when the number of parameters grows past the point of exact fit to the data.
- [Benign overfitting in linear regression](https://doi.org/10.1073/pnas.1907378117) - Peter L. Bartlett, Philip M. Long và cs., 2020, bài báo (miễn phí), Proceedings of the National Academy of Sciences. Gives conditions on the covariance spectrum under which the minimum norm interpolating estimator in linear regression has small prediction risk.

## Nguồn trong kế hoạch

Shalev-Shwartz and Ben-David, *Understanding Machine Learning* (2014); Mohri, Rostamizadeh and Talwalkar, *Foundations of Machine Learning* (2nd edition, 2018); Bach, *Learning Theory from First Principles* (2024).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Benign overfitting in linear regression](https://doi.org/10.1073/pnas.1907378117) - Peter L. Bartlett, Philip M. Long và cs., 2020, bài báo (miễn phí), Proceedings of the National Academy of Sciences. Gives conditions on the covariance spectrum under which the minimum norm interpolating estimator in linear regression has small prediction risk.

### Nghiên cứu gần đây trong kế hoạch

Jacot, Gabriel and Hongler (2018) found the neural tangent kernel. Zhang, Bengio, Hardt, Recht and Vinyals (2017) showed that networks fit random labels. Belkin, Hsu, Ma and Mandal (2019) described double descent, and Bartlett, Long, Lugosi and Tsigler (2020) proved benign overfitting in linear regression. Mei, Montanari and Nguyen (2018) and Chizat and Bach (2018) gave the mean-field limit of two-layer networks. Alon, Bun, Livni, Malliaris and Moran (2022) proved that private learnability is equivalent to finite Littlestone dimension. Ben-David, Hrubeš, Moran, Shpilka and Yehudayoff (2019) found a learning problem whose learnability is independent of ZFC. Brukhim, Carmon, Dinur, Moran and Yehudayoff (2022) characterized multiclass learnability by the DS dimension. Chen, Chewi, Li, Li, Salim and Zhang (2023) proved that diffusion models sample well when the score is learned well.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Combinatorics/SetFamily/Shatter.lean` (VC dimension and the Sauer-Shelah lemma), `Mathlib/Probability/Moments/SubGaussian.lean`; little support for learning theory.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
