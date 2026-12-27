# C31 First-Order Methods

Trang này bằng tiếng Anh: [English](../../volumes/C31-first-order-methods.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C31

Nghiên cứu. Trạng thái: đã lên kế hoạch. Độ dài: 400 trang.

## Trước và sau

Đọc trước: [C17 Convex Analysis](../volumes/C17-convex-analysis.md), [P3 Lý thuyết xác suất](../volumes/P3-probability-theory.md).

## Vì sao nên đọc

Large problems in learning and imaging are solved with gradients only. This volume proves the best rates that gradient methods can reach, shows how computers now find and verify these rates, and treats the stochastic and nonconvex problems of machine learning.

**Cột mốc.** The rate O(L/k^2) is optimal for smooth convex minimization with first-order methods, and the optimized gradient method of Kim and Fessler reaches the exact lower bound.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [First-order and Stochastic Optimization Methods for Machine Learning](https://doi.org/10.1007/978-3-030-39568-1) - Guanghui Lan, 2020, sách, Springer. A text on deterministic and stochastic first-order methods, with accelerated gradient, mirror descent, finite-sum and variance-reduced methods, nonconvex problems and lower complexity bounds.

## Các chương trong kế hoạch

1 The oracle model; 2 Gradient descent; 3 Lower bounds; 4 Acceleration and the optimized gradient method; 5 Performance estimation problems; 6 Proximal methods and operator splitting; 7 Mirror descent; 8 Stochastic gradient descent and variance reduction; 9 Adaptive methods; 10 Stationary points of nonconvex functions; 11 Escaping saddles and the Kurdyka-Łojasiewicz property; 12 Step sizes beyond 1/L.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [First-order and Stochastic Optimization Methods for Machine Learning](https://doi.org/10.1007/978-3-030-39568-1) - Guanghui Lan, 2020, sách, Springer. A text on deterministic and stochastic first-order methods, with accelerated gradient, mirror descent, finite-sum and variance-reduced methods, nonconvex problems and lower complexity bounds.
- [Performance of first-order methods for smooth convex minimization: a novel approach](https://doi.org/10.1007/s10107-013-0653-0) - Yoel Drori và Marc Teboulle, 2014, bài báo (miễn phí), Mathematical Programming. Introduces performance estimation, which writes the worst case of a first-order method as an optimization problem and bounds it by a semidefinite program.
- [Optimized first-order methods for smooth convex minimization](https://doi.org/10.1007/s10107-015-0949-3) - Donghwan Kim và Jeffrey A. Fessler, 2016, bài báo (miễn phí), Mathematical Programming. Derives the optimized gradient method from performance estimation, whose worst-case bound is half that of Nesterov's method and meets the exact lower bound in the milestone of the volume.
- [Smooth strongly convex interpolation and exact worst-case performance of first-order methods](https://doi.org/10.1007/s10107-016-1009-3) - Adrien B. Taylor, Julien M. Hendrickx và cs., 2017, bài báo (miễn phí), Mathematical Programming. Gives interpolation conditions for smooth strongly convex functions, which make performance estimation exact and compute tight worst-case bounds of first-order methods.
- [Acceleration Methods](https://doi.org/10.1561/2400000036) - Alexandre d'Aspremont, Damien Scieur và cs., 2021, bài báo (miễn phí), Foundations and Trends in Optimization. A monograph on acceleration, from Chebyshev methods and Nesterov's method to the optimized gradient method, restarts and proximal variants, with proofs built from performance estimation.
- [Proximal alternating linearized minimization for nonconvex and nonsmooth problems](https://doi.org/10.1007/s10107-013-0701-9) - Jérôme Bolte, Shoham Sabach và cs., 2014, bài báo, Mathematical Programming. Introduces the PALM method and proves that its iterates converge to a critical point for functions with the Kurdyka-Lojasiewicz property.

## Nguồn trong kế hoạch

Nesterov, *Lectures on Convex Optimization* (2018); Beck, *First-Order Methods in Optimization* (2017); Lan, *First-order and Stochastic Optimization Methods for Machine Learning* (2020); d'Aspremont, Scieur and Taylor, *Acceleration Methods* (2021).

## Các nhà toán học

Những người có công trình được tập này trích dẫn nhiều nhất, và những người được chọn cho tập này.

- **Marc Teboulle** - Các tập: [C4](../volumes/C4-optimization.md), [C6](../volumes/C6-signal-processing.md), [C31](../volumes/C31-first-order-methods.md). Số công trình được trích dẫn: 4.

## Kết quả gần đây

Bài báo, bản thảo và báo cáo từ năm 2020. Một tài liệu có ghi chú “Not refereed” thì chưa được một tạp chí bình duyệt.

- [Acceleration Methods](https://doi.org/10.1561/2400000036) - Alexandre d'Aspremont, Damien Scieur và cs., 2021, bài báo (miễn phí), Foundations and Trends in Optimization. A monograph on acceleration, from Chebyshev methods and Nesterov's method to the optimized gradient method, restarts and proximal variants, with proofs built from performance estimation.

### Nghiên cứu gần đây trong kế hoạch

Drori and Teboulle (2014) introduced performance estimation, and Taylor, Hendrickx and Glineur (2017) made it exact. Kim and Fessler (2016) found the optimized gradient method. Altschuler and Parrilo (2023) and Grimmer (2023) proved that long step sizes speed up gradient descent. Carmon, Duchi, Hinder and Sidford (2020) proved lower bounds for finding stationary points. Lee, Simchowitz, Jordan and Recht (2016) proved that gradient descent avoids strict saddles, and Jin, Ge, Netrapalli, Kakade and Jordan (2017) escaped them in polynomial time. Attouch, Bolte and Svaiter (2013) and Bolte, Sabach and Teboulle (2014) proved convergence under the Kurdyka-Łojasiewicz property. Reddi, Kale and Kumar (2018) proved that Adam can fail to converge. Variance reduction (SAG, SVRG, SAGA) and Katyusha (Allen-Zhu 2017) gave optimal finite-sum rates. Bauschke, Bolte and Teboulle (2017) and Lu, Freund and Nesterov (2018) introduced relative smoothness. Su, Boyd and Candès (2016) gave the ODE limit of acceleration.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/Convex`, `Mathlib/Analysis/Calculus/Gradient`; little support for algorithms.

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
