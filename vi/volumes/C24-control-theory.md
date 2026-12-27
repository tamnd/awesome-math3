# C24 Control Theory

Trang này bằng tiếng Anh: [English](../../volumes/C24-control-theory.md).

[Awesome Math 3.0](../README.md) / [Tính toán và ứng dụng](../shelves/C-computation-and-applications.md) / C24

Sau đại học. Trạng thái: đã lên kế hoạch. Độ dài: 450 trang.

## Trước và sau

Đọc trước: [N10 Hệ động lực](../volumes/N10-dynamical-systems.md), [C4 Tối ưu hóa](../volumes/C4-optimization.md), [P4 Quá trình ngẫu nhiên](../volumes/P4-stochastic-processes.md).

Đọc tiếp: [C37 Reinforcement Learning](../volumes/C37-reinforcement-learning.md).

## Vì sao nên đọc

Control theory asks how to steer a system to a goal and keep it there despite noise. This volume treats linear systems, stability, optimal control, filtering and nonlinear controllability, and ends with the control of PDEs.

**Cột mốc.** The Pontryagin maximum principle.

## Bắt đầu từ đây

Những cuốn sách mà nhiều chương của tập này trích dẫn nhất.

- [Calculus of Variations and Optimal Control Theory: A Concise Introduction](https://liberzon.csl.illinois.edu/publications.html) - Daniel Liberzon, 2012, sách (miễn phí), Princeton University Press. [doi](https://doi.org/10.1515/9781400842643). A first graduate course that goes from the calculus of variations to a full proof of the Pontryagin maximum principle, then dynamic programming and linear quadratic control; the author gives a free preliminary copy.
- [Mathematical Control Theory: Deterministic Finite Dimensional Systems](https://www.sontaglab.org/FTPDIR/sontag_mathematical_control_theory_springer98.pdf) - Eduardo D. Sontag, 1998, sách (miễn phí), Springer. [doi](https://doi.org/10.1007/978-1-4612-0577-7). A rigorous text on controllability, observability, feedback stabilization, linear quadratic control and time-optimal control, for linear and nonlinear systems; the author offers the full text free.
- [Control and Nonlinearity](https://doi.org/10.1090/surv/136) - Jean-Michel Coron, 2007, sách, American Mathematical Society. A monograph on the controllability and stabilization of nonlinear systems in finite and infinite dimension, including the return method for nonlinear PDEs where the linearization is not controllable.
- **Robust and Optimal Control** - Kemin Zhou, John C. Doyle và cs., 1996, sách, Prentice Hall. A book on control of uncertain linear systems, with H2 and H-infinity control, Riccati equations, model reduction, the small gain theorem and structured singular values.

## Các chương trong kế hoạch

1 Feedback and the control problem; 2 Controllability and the Kalman rank condition; 3 Observability and duality; 4 Stabilization and pole placement; 5 Lyapunov functions and LaSalle's principle; 6 The linear quadratic regulator and the Riccati equation; 7 The Kalman filter and LQG control; 8 The frequency domain and H∞ control; 9 The Pontryagin maximum principle; 10 Dynamic programming, the HJB equation and viscosity solutions; 11 Nonlinear controllability: Lie brackets and the Chow-Rashevskii theorem; 12 Control of the heat and wave equations.

## Thêm tài liệu

Những tài liệu mà bộ sách chưa trích dẫn, được chọn cho tập này.

- [Mathematical Control Theory: Deterministic Finite Dimensional Systems](https://www.sontaglab.org/FTPDIR/sontag_mathematical_control_theory_springer98.pdf) - Eduardo D. Sontag, 1998, sách (miễn phí), Springer. [doi](https://doi.org/10.1007/978-1-4612-0577-7). A rigorous text on controllability, observability, feedback stabilization, linear quadratic control and time-optimal control, for linear and nonlinear systems; the author offers the full text free.
- [Calculus of Variations and Optimal Control Theory: A Concise Introduction](https://liberzon.csl.illinois.edu/publications.html) - Daniel Liberzon, 2012, sách (miễn phí), Princeton University Press. [doi](https://doi.org/10.1515/9781400842643). A first graduate course that goes from the calculus of variations to a full proof of the Pontryagin maximum principle, then dynamic programming and linear quadratic control; the author gives a free preliminary copy.
- **Robust and Optimal Control** - Kemin Zhou, John C. Doyle và cs., 1996, sách, Prentice Hall. A book on control of uncertain linear systems, with H2 and H-infinity control, Riccati equations, model reduction, the small gain theorem and structured singular values.
- [Control and Nonlinearity](https://doi.org/10.1090/surv/136) - Jean-Michel Coron, 2007, sách, American Mathematical Society. A monograph on the controllability and stabilization of nonlinear systems in finite and infinite dimension, including the return method for nonlinear PDEs where the linearization is not controllable.

## Nguồn trong kế hoạch

Sontag, *Mathematical Control Theory* (2nd edition, 1998); Zhou, Doyle and Glover, *Robust and Optimal Control* (1996); Coron, *Control and Nonlinearity* (2007); Liberzon, *Calculus of Variations and Optimal Control Theory* (2012).

### Nghiên cứu gần đây trong kế hoạch

Fazel, Ge, Kakade and Mesbahi (2018) proved that policy gradient converges globally for the linear quadratic regulator. Dean, Mania, Matni, Recht and Tu (2020) gave sample complexity bounds for learning LQR. Control barrier functions give safety guarantees for nonlinear systems, and Koopman operator methods turn nonlinear control into linear algebra. Coron's return method proves controllability for nonlinear PDEs where linearization fails.

## Toán học hình thức

Vị trí của chủ đề này trong [Mathlib](https://leanprover-community.github.io/mathlib4_docs/), thư viện toán học hình thức trong Lean, theo kế hoạch của tập:

`Mathlib/Analysis/ODE`; no Lyapunov theory (`Mathlib/Control` is about functional programming, not control theory).

---

Được tạo từ [math3-handbook](https://github.com/tamnd/math3-handbook) tại commit `87d30a7`, ngày 27 tháng 12 năm 2026, bản phát hành v0.1.60. Không sửa trang này bằng tay: hãy sửa `data/` hoặc `tools/awesome.py` rồi chạy lại bước build.
