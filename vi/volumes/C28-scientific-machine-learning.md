# C28 Scientific Machine Learning

Trang này bằng tiếng Anh: [English](../../volumes/C28-scientific-machine-learning.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C28

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [C10 Numerical PDE](../volumes/C10-numerical-pde.md), [C12 Mathematics of Machine Learning](../volumes/C12-mathematics-of-machine-learning.md).

## Vì sao nên đọc

Neural networks now solve PDEs, learn solution operators and forecast the weather. This volume states what has been proved about these methods: approximation of functions and operators, error bounds, and the limits that parametric complexity imposes.

**Cột mốc.** Universal approximation of operators by neural operators (Kovachki et al.) and error estimates for DeepONets (Lanthaler, Mishra and Karniadakis 2022).

## Các chương trong kế hoạch

1 The operator learning problem; 2 Neural network approximation in Sobolev spaces; 3 Physics-informed neural networks; 4 The deep Ritz method; 5 Deep BSDE methods for high-dimensional PDEs; 6 Universal approximation of operators: Chen and Chen; 7 DeepONets; 8 Fourier neural operators and neural operators; 9 Approximation rates and parametric complexity; 10 Sample complexity of operator learning; 11 Hybrid solvers; 12 Learned weather prediction.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [An overview on deep learning-based approximation methods for partial differential equations](https://doi.org/10.3934/dcdsb.2022238) - Christian Beck, Martin Hutzenthaler và cs., 2023, bài báo (miễn phí), Discrete and Continuous Dynamical Systems - B. An introduction to deep learning and related Monte Carlo methods for high-dimensional PDEs, which revisits selected approximation results, sketches their proofs and surveys the literature.
- [Neural Operator: Learning Maps Between Function Spaces With Applications to PDEs](https://jmlr.org/papers/v24/21-1524.html) - Nikola Kovachki, Zongyi Li và cs., 2023, bài báo (miễn phí), Journal of Machine Learning Research. Defines neural operators, including the Fourier neural operator, and proves that they approximate continuous nonlinear operators between function spaces, the milestone of the volume.
- [Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations](https://doi.org/10.1016/j.jcp.2018.10.045) - M. Raissi, P. Perdikaris và cs., 2019, bài báo, Journal of Computational Physics. Introduces physics-informed neural networks, which put the PDE residual into the loss and solve forward and inverse problems from sparse data.
- [Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators](https://doi.org/10.1038/s42256-021-00302-5) - Lu Lu, Pengzhan Jin và cs., 2021, bài báo, Nature Machine Intelligence. Introduces the DeepONet, a branch and trunk network built on the Chen-Chen universal approximation theorem for operators, and tests it on ODE and PDE solution operators.
- [Operator Learning: Algorithms and Analysis](https://arxiv.org/abs/2402.15715) - Nikola B. Kovachki, Samuel Lanthaler và cs., 2024, bản thảo (miễn phí). A review of operator learning with a focus on neural operators, which sums up what is known about their approximation theory for maps between Banach spaces of functions.

## Nguồn trong kế hoạch

Kovachki, Li, Liu, Azizzadenesheli, Bhattacharya, Stuart and Anandkumar, "Neural operator: learning maps between function spaces" (*JMLR*, 2023); Kovachki, Lanthaler and Stuart, "Operator learning: algorithms and analysis" (2024); Beck, Hutzenthaler, Jentzen and Kuckuck, "An overview on machine learning methods for partial differential equations" (2023).

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Operator Learning: Algorithms and Analysis](https://arxiv.org/abs/2402.15715) - Nikola B. Kovachki, Samuel Lanthaler và cs., 2024, bản thảo (miễn phí). A review of operator learning with a focus on neural operators, which sums up what is known about their approximation theory for maps between Banach spaces of functions.
- [An overview on deep learning-based approximation methods for partial differential equations](https://doi.org/10.3934/dcdsb.2022238) - Christian Beck, Martin Hutzenthaler và cs., 2023, bài báo (miễn phí), Discrete and Continuous Dynamical Systems - B. An introduction to deep learning and related Monte Carlo methods for high-dimensional PDEs, which revisits selected approximation results, sketches their proofs and surveys the literature.
- [Neural Operator: Learning Maps Between Function Spaces With Applications to PDEs](https://jmlr.org/papers/v24/21-1524.html) - Nikola Kovachki, Zongyi Li và cs., 2023, bài báo (miễn phí), Journal of Machine Learning Research. Defines neural operators, including the Fourier neural operator, and proves that they approximate continuous nonlinear operators between function spaces, the milestone of the volume.
- [Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators](https://doi.org/10.1038/s42256-021-00302-5) - Lu Lu, Pengzhan Jin và cs., 2021, bài báo, Nature Machine Intelligence. Introduces the DeepONet, a branch and trunk network built on the Chen-Chen universal approximation theorem for operators, and tests it on ODE and PDE solution operators.

### Nghiên cứu gần đây trong kế hoạch

Chen and Chen (1995) proved universal approximation of operators. Raissi, Perdikaris and Karniadakis (2019) introduced physics-informed neural networks. E and Yu (2018) introduced the deep Ritz method, and Han, Jentzen and E (2018) solved high-dimensional PDEs by deep learning. Lu, Jin, Pang, Zhang and Karniadakis (2021) introduced DeepONets, and Li et al. (2021) Fourier neural operators. Kovachki et al. (2023) gave the general theory of neural operators. Lanthaler, Mishra and Karniadakis (2022) proved error bounds for DeepONets, and Lanthaler and Stuart proved a curse of parametric complexity. Grohs, Hornung, Jentzen and von Wurstemberger proved that networks overcome the curse of dimensionality for Black-Scholes PDEs. Lam et al. (2023) built GraphCast for medium-range weather.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

Little support.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
